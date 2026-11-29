import random


Nucleotides = ["A", "T", "C", "G"]

def isValid(strand):
    holder = strand.upper() #turns everything in the strand to an uppercase strand

    for base in holder:
        if base not in Nucleotides:
            return False

    return holder

def randStrand(this, length): #naming self this bc no this pointer in python
    this = ''.join([random.choice(Nucleotides) for base in range(length)])
    return this


def baseFrequency(strand):
    strandDict = {"A": 0, "T": 0, "G": 0, "C": 0}

    for base in strand:
        strandDict[base] += 1

    return strandDict

def transcript(strand):
    strand.replace("A", "R")
    strand.replace("T", "A")
    strand.replace("R", "T")
    strand.replace("C", "R")
    strand.replace("G", "C")
    strand.replace("R", "G")

def translate(strand):
    strand.replace("A", "R")
    strand.replace("T", "A")
    strand.replace("R", "U")
    strand.replace("C", "R")
    strand.replace("G", "C")
    strand.replace("R", "G")