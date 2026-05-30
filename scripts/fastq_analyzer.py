from Bio import SeqIO

# Parse the FASTQ file
fastq_file = "/home/rishab/phd_projects/data/fastqc_practice/sample.fastq"

lengths = []
gc_contents = []
read_count = 0

for record in SeqIO.parse(fastq_file, "fastq"):
    seq = str(record.seq)
    length = len(seq)
    gc = (seq.count("G") + seq.count("C")) / length * 100
    lengths.append(length)
    gc_contents.append(gc)
    read_count += 1

# Print full summary
print(f"{'='*40}")
print(f"  FASTQ FILE ANALYSIS SUMMARY")
print(f"{'='*40}")
print(f"Total reads:      {read_count}")
print(f"Average length:   {sum(lengths)/len(lengths):.1f} bp")
print(f"Average GC%:      {sum(gc_contents)/len(gc_contents):.1f}%")
print(f"Min GC%:          {min(gc_contents):.1f}%")
print(f"Max GC%:          {max(gc_contents):.1f}%")
print(f"{'='*40}")

# GC distribution in terminal
print("\nGC% Distribution (terminal histogram):")
bins = [0,20,30,40,50,60,70,80,100]
for i in range(len(bins)-1):
    count = sum(1 for g in gc_contents if bins[i] <= g < bins[i+1])
    bar = "█" * (count // 50)
    print(f"  {bins[i]:3d}-{bins[i+1]:3d}%: {bar} ({count})")
