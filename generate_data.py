import random

random.seed(42)

def generate_sequence(length):
    bases = ['A', 'T', 'G', 'C']
    return ''.join(random.choice(bases) for _ in range(length))

def generate_quality(length):
    return ''.join(chr(random.randint(33, 73)) for _ in range(length))

def generate_fastq(filename, label):
    with open(filename, 'w') as f:
        for i in range(500):
            seq = generate_sequence(100)
            
            # لو cancer نزود mutations
            if label == "cancer":
                seq = list(seq)
                for j in range(len(seq)):
                    if random.random() < 0.1:
                        seq[j] = random.choice(['A','T','G','C'])
                seq = ''.join(seq)

            qual = generate_quality(100)

            f.write(f"@SEQ_{i}\n")
            f.write(seq + "\n")
            f.write("+\n")
            f.write(qual + "\n")

# generate files
generate_fastq("data/healthy_01.fastq", "healthy")
generate_fastq("data/healthy_02.fastq", "healthy")

generate_fastq("data/cancer_01.fastq", "cancer")
generate_fastq("data/cancer_02.fastq", "cancer")