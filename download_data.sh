#!/bin/bash
set -e

# Create the data directory
mkdir -p ~/P00_Final_Project_Data
cd ~/P00_Final_Project_Data

# Download RNA-seq count matrix
wget -c https://ftp.ncbi.nlm.nih.gov/geo/series/GSE164nnn/GSE164416/suppl/GSE164416_DP_htseq_counts.txt.gz

# Download sample metadata
wget -c https://ftp.ncbi.nlm.nih.gov/geo/series/GSE164nnn/GSE164416/matrix/GSE164416_series_matrix.txt.gz

# Unzip count matrix
if [ -f GSE164416_DP_htseq_counts.txt.gz ]; then
    gunzip GSE164416_DP_htseq_counts.txt.gz
fi