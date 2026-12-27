set -e
K=~/kit/v3d/mm_01_en; mkdir -p $K/harish; mv $K/raw.mp3 $K/voice.mp3 $K/words.json $K/voice_source.txt $K/harish/
bash ~/kit/voice_in.sh $K "https://elevenlabsusercontent.com/database/workspace/0a95cc3c310f4b549dd4139c93261054/content_generation/eXwtETIaHnx2VettxTCp/B4uTtUFWiZ1o29ojDZ9F/content.mp3?Expires=1798466400&KeyName=assets-cdn-key-1&Signature=yDLRFw-v_IAz2x_w-RCdW9tLqws="; echo "elevenlabs Midhun yOkKqKIpnYVC7FQVqNmk" > $K/voice_source.txt
