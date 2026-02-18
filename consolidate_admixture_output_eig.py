"""
This script was written in July 2025 by Kelsey Witt Dillon. The script takes a series of admixture input files and a text file with sample names
and population information, and outputs a space-delimited file with columns for individual ID, population, and each of the ancestry component
proportions for all of the k-values included in the input. This file is suitable for plotting in R with pophelper.

Usage: python3 consolidate_admixture_output_eig.py

The "filelist" variable specifies an input file that has sample name and population information. A .ind file (from the eigenstrat format) is used
here. The .ind file must have the individuals listed in the same order as the admixture output files. The "admixturePrefix" variable specifies
the file name for each of the admixture input files, and should be adjusted to fit your input file. The series of variables labeled "admix2Q",
"admix3Q", etc., specify the full file name of the admixture input files, and you can adjust the suffix if necessary. If you want to add more 
or fewer k-values, simply adjust the number of input files. You will also need to adjust the "header" variable to reflect the additional (or 
fewer) k-values, following the pattern below.

For questions, please contact Kelsey Witt Dillon at kwittdi [at] clemson.edu
"""

filelist = "bt9_taurine.ind"
admixPrefix = "bt9_taurine_admix"

admix2Q = admixPrefix + ".2.Q"
admix3Q = admixPrefix + ".3.Q"
admix4Q = admixPrefix + ".4.Q"
admix5Q = admixPrefix + ".5.Q"
admix6Q = admixPrefix + ".6.Q"
admix7Q = admixPrefix + ".7.Q"
admix8Q = admixPrefix + ".8.Q"

def pullAdmixInfo(file,output):
    kLine = file.readline()
    output.append(kLine[:-1])
    return output

outfile = admixPrefix + ".input.txt"
with open(outfile, 'w') as f:
    header = "Ind Pop 2:1 2:2 3:1 3:2 3:3 4:1 4:2 4:3 4:4 5:1 5:2 5:3 5:4 5:5 6:1 6:2 6:3 6:4 6:5 6:6 7:1 7:2 7:3 7:4 7:5 7:6 7:7 8:1 8:2 8:3 8:4 8:5 8:6 8:7 8:8\n"
    f.write(header)
    with open(filelist) as g:
        k2 = open(admix2Q)
        k3 = open(admix3Q)
        k4 = open(admix4Q)
        k5 = open(admix5Q)
        k6 = open(admix6Q)
        k7 = open(admix7Q)
        k8 = open(admix8Q)
        admixList = [k2,k3,k4,k5,k6,k7,k8]
        for iLine in g:
            outLine = []
            iSpline = iLine[:-1].split(sep="\t")
            indName, _, pop = iSpline[0:3]
            indLabel = ""
            if "Ancient" in indName:
                indLabel = indName[8:]
            elif "Modern" in indName:
                indLabel = indName[7:]
            else:
                indLabel = indName
            outLine.append(indLabel)
            outLine.append(pop)
            for admixFile in admixList:
                outLine = pullAdmixInfo(admixFile,outLine)
            finalOutput = " ".join(outLine) + "\n"
            f.write(finalOutput)
        k2.close()
        k3.close()
        k4.close()
        k5.close()
        k6.close()
        k7.close()
        k8.close()
