#!/usr/bin/env python3
# Final exam alternative assignment (Due 12/9/2025)
# Nicole Decocker
import time

def trash_nl(line):
    return line[:-1] if line.endswith("\n") else line #important 

def rFASTQ():
    readlist = []
    with open("assignment2v2.fastq", "r") as ahd:  
        head = ahd.readline() 
        while head != "":    
            head = trash_nl(head)
            sequence = trash_nl(ahd.readline())
            plus = trash_nl(ahd.readline())
            q_score = trash_nl(ahd.readline())
            readlist.append({"head": head, "sequence": sequence, "plus": plus, "q_score": q_score})    
            head = ahd.readline() 
    return readlist

def score_change(char):
    return ord(char) - 64

def sld_window_trimm(sequence, q_score, qscore_cut):
    window_size = 5
    scores_list = [score_change(c) for c in q_score]
    for s in range(len(scores_list) - window_size + 1):
        window = scores_list[s:s + window_size]
        avg_q = sum(window) / window_size
        if avg_q < qscore_cut:
            sequence = sequence[:s]
            q_score = q_score[:s]
            scores_list = scores_list[:s]
            break

    for s in range(len(scores_list) - window_size, -1, -1):
        window = scores_list[s:s + window_size]
        avg_q = sum(window) / window_size
        if avg_q < qscore_cut:
            sequence = sequence[:s + window_size]
            q_score = q_score[:s + window_size]
            break
    return sequence, q_score

def w_fastq(readlist, outname="assignment2_trimmed.fastq"):
    with open(outname, "w") as out:
        for r in readlist:
        	out.write(f"{r['head']}\n{r['sequence']}\n{r['plus']}\n{r['q_score']}\n")
            
def trim_all_readlist(readlist, qscore_cut):
    trimmed = []
    any_trimmed = False
    num_trimmed_readlist = 0
    for s in readlist:
        trimmed_sequence, trimmed_q_score = sld_window_trimm(s["sequence"], s["q_score"], qscore_cut)
        if trimmed_sequence != s["sequence"]:
            any_trimmed = True
            num_trimmed_readlist += 1
        trimmed.append({"head": s["head"], "sequence": trimmed_sequence, "plus": s["plus"], "q_score": trimmed_q_score})
    return trimmed, any_trimmed, num_trimmed_readlist

# This is a function to entertain you while the program is running
# Documentation is cool. Keeps the flow going.
def interrupting_cow():
    print("Knock knock.")
    input("Press Enter...")
    print("Who's there?")
    input("Press Enter...")
    print("Interrupting cow.")
    input("Press Enter...")
    print("Interrupting cow wh", end='')
    time.sleep(0.5) # Dramatic pause
    print("-MOO!")

interrupting_cow()

def main():
    qscore_cut = float(input("Please enter quality score cutoff: "))
    readlist = rFASTQ() 
    trimmed_readlist, any_trimmed, num_trimmed_readlist = trim_all_readlist(readlist, qscore_cut)
    if not any_trimmed:
        print(f"No trimming occurred at quality score: {qscore_cut} \nOutput file will not be created.")
        return  
    print(f"Trimming reads...\nNumber of reads trimmed: {num_trimmed_readlist}")
    print("Creating assignment2_trimmed.fastq")
    w_fastq(trimmed_readlist)
if __name__ == "__main__":
    main()
