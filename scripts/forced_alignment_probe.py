"""Experimental Bengali CTC alignment on two coarse clips. Not verified timing."""
import json,unicodedata,wave
from pathlib import Path
import numpy as np
import torch, torchaudio
from transformers import Wav2Vec2ForCTC,Wav2Vec2Processor

MODEL='tanmoyio/wav2vec2-large-xlsr-bengali'
CASES=[(0,4,'আমি নিজের আম্মার দ্বিতীয় বিয়েতে যাইনি।'),
       (161,175,'অথচ আব্বা মারা যাওয়ার দিন আমি স্বামীর বাড়ি থেইকা হাসপাতালে পৌঁছানোর আগেই সব শেষ হইয়া গেল।')]
processor=Wav2Vec2Processor.from_pretrained(MODEL)
model=Wav2Vec2ForCTC.from_pretrained(MODEL).eval()
torch.set_num_threads(4)
blank=processor.tokenizer.pad_token_id
vocab=processor.tokenizer.get_vocab()
results=[]
with wave.open('inputs/narration.wav','rb') as src:
    assert src.getnchannels()==1 and src.getsampwidth()==2 and src.getframerate()==24000
    for start,end,text in CASES:
        src.setpos(start*24000); raw=src.readframes((end-start)*24000)
        samples=np.frombuffer(raw,dtype='<i2').astype('float32')/32768.0
        waveform=torchaudio.functional.resample(torch.from_numpy(samples),24000,16000)
        # Keep Bengali graphemes and spaces; strip punctuation, verify vocabulary.
        clean=' '.join(''.join(c if unicodedata.category(c)[0] in 'LMN' or c.isspace() else ' ' for c in unicodedata.normalize('NFC',text)).split())
        missing=sorted(set(clean.replace(' ','|'))-set(vocab))
        if missing:raise ValueError(f'unsupported characters: {missing}')
        targets=processor.tokenizer(clean,add_special_tokens=False).input_ids
        if processor.tokenizer.unk_token_id in targets:raise ValueError('unknown target token')
        inputs=processor(waveform.numpy(),sampling_rate=16000,return_tensors='pt')
        with torch.inference_mode():
            logits=model(inputs.input_values).logits
            logprobs=torch.log_softmax(logits,dim=-1)
            ids,scores=torchaudio.functional.forced_align(logprobs,torch.tensor([targets]),blank=blank)
        spans=torchaudio.functional.merge_tokens(ids[0],scores[0],blank=blank)
        if len(spans)!=len(targets):raise ValueError('CTC token/span mismatch')
        duration=len(waveform)/16000; frames=logprobs.shape[1]
        words=[];chars=[];starts=[];ends=[];conf=[]
        def add_word():
            if chars:words.append({'word':''.join(chars),'startSec':round(start+min(starts)*duration/frames,3),
                'endSec':round(start+max(ends)*duration/frames,3),'meanTokenScore':round(sum(conf)/len(conf),4)})
        for token,span in zip(targets,spans):
            symbol=processor.tokenizer.convert_ids_to_tokens(int(token))
            if symbol=='|':add_word();chars=[];starts=[];ends=[];conf=[]
            else:chars.append(symbol);starts.append(span.start);ends.append(span.end);conf.append(float(span.score))
        add_word()
        results.append({'audioWindowStart':start,'audioWindowEnd':end,'assumedScript':text,'normalizedAssumedScript':clean,
                        'unreviewedWords':words,'status':'forced onto ASSUMED script; NOT validated against actual speech'})
        print('CTC probe window',start,end,'words',len(words),flush=True)
out=Path('alignment-probe');out.mkdir(exist_ok=True)
(out/'ctc-probe.json').write_text(json.dumps({'model':MODEL,'status':'EXPERIMENT ONLY; NOT LISTENING VERIFIED OR PRODUCTION TIMING',
 'risk':'Incorrect or unspoken script can be forcibly fitted; scores do not establish correctness.',
 'cases':results},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
