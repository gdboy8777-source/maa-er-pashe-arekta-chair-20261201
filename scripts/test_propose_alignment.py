from propose_alignment import norm,propose

def test():
    assert norm('মিতু, তুই কি আসতেছিস?')=='মিতু তুই কি আসতেছিস'
    seg=[{'start':1.2,'end':2.6,'text':'মিতু তুই কি আসতেছিস না মা'}, {'start':3.0,'end':4.0,'text':'আমি নিজের আম্মার কথা শুনলাম'}]
    r=propose('মিতু, তুই কি আসতেছিস না মা?\nঅচেনা ভিন্ন বাক্য।',seg)
    assert r[0]['candidateStartSec']==1.2 and r[0]['status']=='unreviewed-candidate'
    assert r[1]['candidateStartSec'] is None and r[1]['status']=='unmatched-review-required'
    print('Conservative candidate matcher tests passed; output is not verified timing.')

if __name__=='__main__':test()
