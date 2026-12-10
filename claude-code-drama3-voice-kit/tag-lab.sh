#!/bin/sh
# Tag lab lines (Taiwanese Mandarin young female + Chinese stage directions).
# Pick one with:  sh tag-lab.sh 1   (0-6)
K=.claude/hooks/karaoke.py
case "$1" in
  0) echo "九折算成負九百，現在修好囉，測試全部都過了啦。"; say -v Meijia "九折算成負九百，現在修好囉，測試全部都過了啦。" ;;
  1) python3 $K "[輕聲耳語] 欸完蛋了，我好像把正式資料庫刪掉了。開玩笑的啦，測試全部都過了喔。" ;;
  2) python3 $K "欸完蛋了，我好像把正式資料庫刪掉了。[輕聲耳語] 開玩笑的啦，測試全部都過了喔。" ;;
  3) python3 $K "[驚訝，倒吸一口氣] え、本当に…？ [語氣放軟，露出微笑] テスト、全部通ったよ。" ;;
  4) python3 $K "[煩躁，小聲嘀咕] 編譯怎麼又掛掉了啦。[深嘆一口氣] 今天都第三次了喔。" ;;
  5) python3 $K "九折算成負九百，現在修好囉，測試全部都過了啦。" ;;
  6) python3 $K "[覺得好笑，輕聲搖頭] 九折算成負九百，[鬆了口氣，開心] 現在修好囉，測試全部都過了啦。" ;;
  *) echo "usage: sh tag-lab.sh 0-6" ;;
esac
