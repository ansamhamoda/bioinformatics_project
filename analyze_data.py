from Bio import SeqIO

file_paths = [
    "data/healthy_01.fastq",
    "data/healthy_02.fastq",
    "data/cancer_01.fastq",
    "data/cancer_02.fastq"
]

for file_path in file_paths:
    count = 0
    total_length = 0
    gc_count = 0

    for record in SeqIO.parse(file_path, "fastq"):
        seq = record.seq
        count += 1
        total_length += len(seq)
        gc_count += seq.count("G") + seq.count("C")

    avg_length = total_length / count
    gc_content = (gc_count / total_length) * 100

    print("File:", file_path)
    print("Number of reads:", count)
    print("Average length:", avg_length)
    print("GC Content:", gc_content, "%")
    print("---------------------------")