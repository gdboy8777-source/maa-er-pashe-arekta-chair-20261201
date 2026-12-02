"""Guardrail for future human-reviewed timing; never derives or supplies timestamps."""
import argparse,json,math,sys
from pathlib import Path

FPS=24
DURATION=947.83
TOTAL_FRAMES=math.ceil(FPS*DURATION)

def validate(data,expected_panels):
    errors=[]
    if data.get('review_status')!='human_audio_reviewed':errors.append('review_status must explicitly be human_audio_reviewed')
    if not isinstance(data.get('reviewer'),str) or not data['reviewer'].strip():errors.append('named reviewer required')
    if data.get('fps')!=FPS:errors.append('fps must be 24')
    if data.get('duration_frames')!=TOTAL_FRAMES:errors.append(f'duration_frames must be {TOTAL_FRAMES}')
    shots=data.get('shots')
    if not isinstance(shots,list) or not shots:return errors+['shots must be a non-empty list']
    previous=0;seen=set()
    for index,s in enumerate(shots,1):
        pre=f'shot {index}'
        if not isinstance(s,dict):errors.append(pre+': must be object');continue
        a,b=s.get('start_frame'),s.get('end_frame')
        if type(a)!=int or type(b)!=int:errors.append(pre+': integer frame bounds required');continue
        if a!=previous:errors.append(f'{pre}: gap or overlap: expected start {previous}, got {a}')
        if b<=a or b>TOTAL_FRAMES:errors.append(pre+': end must be after start and within duration')
        previous=b
        panels=s.get('panel_ids')
        if not isinstance(panels,list) or not panels:errors.append(pre+': panel IDs required')
        else:
            for p in panels:
                if not isinstance(p,str):errors.append(pre+': panel ID must be string');continue
                if p not in expected_panels:errors.append(pre+': unknown panel '+p)
                seen.add(p)
        for item in s.get('dialogue',[]):
            if not isinstance(item,dict):errors.append(pre+': dialogue must be object');continue
            d0,d1=item.get('start_frame'),item.get('end_frame')
            if type(d0)!=int or type(d1)!=int or not(a<=d0<d1<=b):errors.append(pre+': dialogue span outside shot or invalid')
            if not isinstance(item.get('speaker'),str) or not item['speaker'].strip():errors.append(pre+': dialogue speaker required')
            if item.get('kind')!='character_dialogue':errors.append(pre+': only character dialogue is permitted in lip-sync spans')
    if previous!=TOTAL_FRAMES:errors.append(f'final shot ends at {previous}, not {TOTAL_FRAMES}')
    missing=expected_panels-seen
    if missing:errors.append('missing storyboard panel IDs: '+', '.join(sorted(missing)))
    return errors

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('timing_map',type=Path);args=parser.parse_args()
    inventory=json.loads(Path('production/shot_inventory.json').read_text(encoding='utf8'))
    panel_ids={row['shotId'] for row in inventory}
    data=json.loads(args.timing_map.read_text(encoding='utf8'))
    errors=validate(data,panel_ids)
    if errors:
        for error in errors: print('ERROR:',error,file=sys.stderr)
        raise SystemExit(1)
    print('Structural checks passed. This does NOT independently verify audio, wording, acting, phonemes, or reviewer accuracy.')
if __name__=='__main__':main()
