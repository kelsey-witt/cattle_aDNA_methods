"""
This script was written in March 2025 by Kelsey Witt Dillon. The script takes a series of single-chromosome vcf files, and converts them to the
.geno and .snp files used in eigenstrat format. It also converts the chromosome names from ncbi accessions to numbers, which works better for
downstream analyses. Paired with a .ind file, these data can be used as inputs for smartpca.

Usage: python3 BT9_indchr_vcf_to_PCA.py

The "infile_prefix" variable is used for both the VCF input file and your output file, and assumes that you want to use the same file name 
prefix for both. The "genotype_outfile" and "snp_outfile" name the .genotypes and .snps file, respectively. The cattleChroms dictionary 
converts the chromosome accessions to chromosome numbers, and can be changed to reflect any species you are working with. The "vcf" variable
specifies the VCF input file name. 

For questions, please contact Kelsey Witt Dillon at kwittdi [at] clemson.edu
"""

import gzip
import re
import sys
import csv
import random

infile_prefix = "cattle_bt9_genomewide"

genotype_outfile = infile_prefix + ".genotypes"
snp_outfile = infile_prefix + ".snps"

cattleChroms = {"NC_037328.1": "1", "NC_037329.1": "2", "NC_037330.1": "3", "NC_037331.1": "4", "NC_037332.1": "5", "NC_037333.1": "6", "NC_037334.1": "7", \
    "NC_037335.1": "8", "NC_037336.1": "9", "NC_037337.1": "10", "NC_037338.1": "11", "NC_037339.1": "12", "NC_037340.1": "13", "NC_037341.1": "14", \
        "NC_037342.1": "15", "NC_037343.1": "16", "NC_037344.1": "17", "NC_037345.1": "18", "NC_037346.1": "19", "NC_037347.1": "20", "NC_037348.1": "21", \
            "NC_037349.1": "22", "NC_037350.1": "23", "NC_037351.1": "24", "NC_037352.1": "25", "NC_037353.1": "26", "NC_037354.1": "27", "NC_037355.1": "28", \
                "NC_037356.1": "29", "NC_037357.1": "X"}

geno = open(genotype_outfile, 'w')
snp = open(snp_outfile, 'w')

for chrom in cattleChroms:
    numChrom = cattleChroms[chrom]
    vcf =  infile_prefix + "_chr" + numChrom + ".vcf.gz"
    with gzip.open(vcf, 'rt') as mf:
        next(mf)
        next(mf)
        next(mf)
        next(mf)
        for mod_line in mf:
            line = mod_line.split()
            mod_position, _, ref_allele, mod_alt_allele = line[1:5]
            snpLine = ". \t" + numChrom + "\t 0.0 \t" + str(mod_position) + "\t" + ref_allele + \
            "\t" + mod_alt_allele + "\n"
            snp.write(snpLine)
            genotypeList = ""
            for col in range(9,len(line)):
                numRef = str(line[col].count("0")*2)
                if line[col] ==".":
                    numRef = 9
                genotypeList += str(numRef)
            genotypeList += "\n"
            geno.write(genotypeList)
geno.close()
snp.close()
