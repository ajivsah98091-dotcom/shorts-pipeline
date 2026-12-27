pip install -q faster-whisper librosa soundfile 2>&1 | tail -1
g=https://storage.googleapis.com/eleven-public-prod/database/workspace; a=$g/ed9b05e6324c457685490352e9a1ec90/voices; b=$g/514d94e9241c48e8b7905375729c436f/voices
mkdir -p c; cd c
curl -sfL -o Raunak.mp3 $a/QD3mM8iI4N1qizZxCXmc/2ALIlCUASPYe98YUSRwQ.mp3
curl -sfL -o Shardul.mp3 $a/6EphsklDopDQ6eRkwNHT/90rFirV9IdBPBF0CQsAR.mp3
curl -sfL -o Kuber.mp3 $a/sZk20flPPGUa0sDxsZ8t/sSLn8J92M2dCXFbgtf64.mp3
curl -sfL -o YatinEpic.mp3 $a/hB9XGyyml5aa3xMW6WVp/2qQeYucNukaErdui6VKc.mp3
curl -sfL -o Agastya.mp3 $a/OP4mb6t8IIaNi5Fu5FuJ/UVeSWMzjpVviikBMX7f6.mp3
curl -sfL -o Raghav.mp3 $a/jwSK1od8qQ3xXXgaU8zX/Cby65fyiXCFWO6ZdZndb.mp3
curl -sfL -o Reyaansh.mp3 $b/8WmSvG0bwxybNvWVamWH/JFhDrHpQSa7kj5XpYSD2.mp3
cat > m.py <<'P'
import glob,librosa,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("medium",compute_type="int8")
for f in sorted(glob.glob("*.mp3")):
    y,sr=librosa.load(f,sr=22050); s,i=m.transcribe(f,language="hi",word_timestamps=True); W=[w for g in s for w in g.words]
    f0,_,_=librosa.pyin(y,fmin=60,fmax=400,sr=sr); f0=f0[~np.isnan(f0)]; S=np.abs(librosa.stft(y))**2; fr=librosa.fft_frequencies(sr=sr)
    st=12*np.log2(f0/np.median(f0)); r=librosa.feature.rms(y=y)[0]; r=20*np.log10(r[r>r.max()*.05]); ph=10*np.log10(S[(fr>300)&(fr<8000)].sum()/S.sum()); cl=10*np.log10(S[(fr>2000)&(fr<5000)].sum()/S.sum())
    print(f"CMP {f[:-4]}: {i.duration:.0f}s {len(W)/max(.1,W[-1].end-W[0].start)*60:.0f} wpm | pitch {np.median(f0):.0f} Hz, melody +-{np.std(st):.1f} semitones | loudness range {np.percentile(r,95)-np.percentile(r,10):.0f} dB | heard on a phone {ph:.1f} dB, clarity {cl:.1f} dB | sureness {np.mean([w.probability for w in W]):.2f}")
    print("   "," ".join(w.word.strip() for w in W)[:260])
P
python3 m.py
