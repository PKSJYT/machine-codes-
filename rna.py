import requests
from Bio import SeqIO
from io import StringIO

# Your list of accessions to search
accessions = ['CP007604',
'JOKW01000037',
'LFCB01000022',
'LFIR01000016',
'LFIS01000013',
'LFIT01000012',
'LFIU01000009',
'LFJR01000004',
'LFKG01000012',
'LFKK01000014',
'LFKN01000007',
'LFLE01000050',
'LIXF01000052',
'LJXK02000025',
'LLVX02000023',
'LQNA02000030',
'CP012905',
'JPXD01000004',
'JSUZ01000036',
'JSXB01000002',
'JSXT01000004',
'JSXU01000039',
'JSXV01000008',
'JSXW01000018',
'JSXX01000036',
'JSXY01000001',
'JTDG01000004',
'LELJ01000001',
'LFBX01000003',
'LFBY01000012',
'LFBZ01000008',
'LFCA01000016',
'LFDR01000015',
'LFKE01000044',
'LFKF01000018',
'LFKH01000024',
'LFKI01000013',
'LFKJ01000001',
'LFKM01000004',
'LIXG01000043',
'LIXH01000047',
'LJXL02000024',
'LQNE02000028']

def fetch_rnacentral_16s(accession):
    """Search RNAcentral API for 16S rRNA matching a specific INSDC accession."""
    base_url = "https://rnacentral.org/api/v1/rna/"
    params = {
        "description": "16S ribosomal RNA",
        "xref_accession": accession
    }

    response = requests.get(base_url, params=params)
    if response.status_code != 200:
        print(f"Failed for {accession}: {response.status_code}")
        return None

    results = response.json().get("results", [])
    sequences = []
    for entry in results:
        seq = entry.get("sequence")
        urs = entry.get("urs")
        taxid = entry.get("taxid")
        if seq:
            fasta = f">{urs}_{taxid}\n{seq}"
            sequences.append(fasta)
    return sequences

# Output file
output_fasta = "rna_sequences_16S.fasta"
with open(output_fasta, "w") as out:
    for acc in accessions:
        print(f"Searching for {acc}...")
        seqs = fetch_rnacentral_16s(acc)
        if seqs:
            for s in seqs:
                out.write(s + "\n")
        else:
            print(f"No 16S found for {acc}")

print("✅ Done. Saved to:", output_fasta)