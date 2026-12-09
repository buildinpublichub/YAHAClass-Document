// Draws an idle line in the macOS system font, as PNGs <rows> terminal rows tall:
// 0.png ... N.png, where k.png holds the first k characters (and a cursor bar
// while typing), all the same size so the band swaps them in place.
// usage: osascript -l JavaScript render-text.js <text> <color> <out dir> [row px] [size]
// size: the text's size against the terminal's own text (1 = the same)
// prints: <columns> <characters> <rows>
ObjC.import('AppKit');

const NAMES = {
  red: '#e06c6c', green: '#7cc47c', blue: '#6c9ee0', cyan: '#56c2d6', magenta: '#c678dd',
  yellow: '#e5c07b', orange: '#d97757', white: '#f0f0f0', gray: '#9a9a9a', grey: '#9a9a9a', black: '#202020',
};

function parseColor(value) {
  let hex = NAMES[String(value).toLowerCase()] || String(value);
  if (/^#[0-9a-f]{3}$/i.test(hex)) hex = '#' + hex.slice(1).split('').map(c => c + c).join('');
  if (!/^#[0-9a-f]{6}$/i.test(hex)) hex = NAMES.orange;
  const n = parseInt(hex.slice(1), 16);
  return $.NSColor.colorWithSRGBRedGreenBlueAlpha(((n >> 16) & 255) / 255, ((n >> 8) & 255) / 255, (n & 255) / 255, 1);
}

function run(argv) {
  const text = argv[0];
  const color = parseColor(argv[1]);
  const dir = argv[2];
  const row = Math.max(16, Math.round(parseFloat(argv[3] || '64') / 2) * 2);
  const size = Math.min(3, Math.max(0.5, parseFloat(argv[4] || '1.1') || 1.1));
  const points = row * 0.77 * size; // a terminal's text is about 0.77 of its row
  const rows = Math.min(3, Math.max(1, Math.ceil((points * 1.3) / row)));
  const H = row * rows;
  const font = $.NSFont.systemFontOfSizeWeight(points, $.NSFontWeightRegular);
  const attrs = $.NSDictionary.dictionaryWithObjectsForKeys($([font, color]), $([$.NSFontAttributeName, $.NSForegroundColorAttributeName]));
  const width = s => $(s).sizeWithAttributes(attrs).width;
  const chars = Array.from(text);
  // Stand the words on the character's feet: its feet end an eighth of a row above the
  // band's bottom, and ideographs reach about 0.11 em below the baseline.
  const feet = row * 0.125;
  const baseline = feet + points * 0.11;
  const drawY = baseline + font.descender; // the drawing's origin is the line's bottom, descender included
  const bar = Math.max(2, Math.round(points * 0.12));
  const columns = Math.ceil((width(text) + bar + 10) / (row / 2));
  const W = columns * (row / 2);
  $.NSFileManager.defaultManager.createDirectoryAtPathWithIntermediateDirectoriesAttributesError($(dir), true, $(), null);
  for (let k = 0; k <= chars.length; k++) {
    const part = chars.slice(0, k).join('');
    const rep = $.NSBitmapImageRep.alloc.initWithBitmapDataPlanesPixelsWidePixelsHighBitsPerSampleSamplesPerPixelHasAlphaIsPlanarColorSpaceNameBytesPerRowBitsPerPixel(
      null, W, H, 8, 4, true, false, $.NSDeviceRGBColorSpace, 0, 0);
    $.NSGraphicsContext.saveGraphicsState;
    $.NSGraphicsContext.setCurrentContext($.NSGraphicsContext.graphicsContextWithBitmapImageRep(rep));
    $(part).drawAtPointWithAttributes($.NSMakePoint(2, drawY), attrs);
    if (k < chars.length) {
      color.setFill;
      $.NSRectFill($.NSMakeRect(2 + width(part) + 3, feet, bar, points * 0.95));
    }
    $.NSGraphicsContext.restoreGraphicsState;
    rep.representationUsingTypeProperties($.NSBitmapImageFileTypePNG, $()).writeToFileAtomically($(dir + '/' + k + '.png'), true);
  }
  return columns + ' ' + chars.length + ' ' + rows;
}
