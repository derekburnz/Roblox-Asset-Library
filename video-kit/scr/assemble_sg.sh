#!/bin/bash
# assemble_sg.sh <variant teaser|launch> <out.mp4> : snow_globe render + its end card + the day line voiced over the card
set -e
V=$1; OUT=$2; CD=3.2
W=/tmp/claude-0/rs/asm_snow_globe_$V; mkdir -p $W; cd /tmp/claude-0/rs
[ -f videos/snow_globe/out/final.mp4 ] || /tmp/claude-0/venv/bin/python tools/finish.py snow_globe --no-music 2>&1 | tail -1
cd $W
cp /tmp/claude-0/scr/endcard-$V.png endcard.png
ffmpeg -y -loglevel error -loop 1 -t $CD -i endcard.png -vf "fps=30,format=yuv420p,fade=t=in:st=0:d=0.25" -c:v libx264 -crf 16 end.mp4
ffmpeg -y -loglevel error -i /tmp/claude-0/rs/videos/snow_globe/out/final.mp4 -an -vf "tpad=start_duration=0.5:start_mode=clone" -c:v libx264 -crf 16 -r 30 main.mp4
printf "file 'main.mp4'\nfile 'end.mp4'\n" > l.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -c copy v.mp4
T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 v.mp4)
TM=$(ffprobe -v error -show_entries format=duration -of csv=p=0 main.mp4)
D=$(python3 -c "print(int(($TM+0.25)*1000))")
TAG=/tmp/claude-0/rs/videos/snow_globe_tag_$V/audio/voice.wav
M=/tmp/claude-0/rs/music/CatCafe_Music_JukeboxBakeryBounce.ogg
ffmpeg -y -loglevel error -i v.mp4 -i /tmp/claude-0/rs/videos/snow_globe/audio/mix.m4a -i $M -i $TAG -filter_complex "[3:a]aresample=48000,adelay=$D:all=1,acompressor=threshold=0.25:ratio=2.5:attack=5:release=150:makeup=2.0[tg];[1:a]aresample=48000,adelay=500:all=1,acompressor=threshold=0.25:ratio=2.5:attack=5:release=150:makeup=2.0[mx];[mx][tg]amix=inputs=2:normalize=0:duration=longest,apad,atrim=0:$T,asplit=2[vo][sc];[2:a]atempo=0.9,atrim=0:$T,volume=0.5[m0];[m0][sc]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=300[md];[md]afade=t=out:st=$(python3 -c "print($T-1.0)"):d=1.0[mf];[vo][mf]amix=inputs=2:normalize=0,alimiter=limit=0.9[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart -t $T "$OUT"
echo "total $T -> $OUT"
