import json
import os
from rdflib import Graph, Namespace, URIRef, Literal
from rdflib.namespace import RDF, OWL, XSD

# Setup Path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_FILE = os.path.join(BASE_DIR, 'data', 'hasil_integrasi.json')
OUTPUT_FILE = os.path.join(BASE_DIR, 'ontology', 'model.owl')

# Setup Namespace
EX = Namespace("http://www.semanticweb.org/uaskbas/ontologies/2026/interoperability#")

def buat_ontology():
    g = Graph()
    g.bind("ex", EX)
    g.bind("owl", OWL)
    
    # Deklarasi Ontology
    g.add((EX[""], RDF.type, OWL.Ontology))
    
    # === TAMBAHAN BARU: DEKLARASI FORMAL BUAT PROTÉGÉ ===
    # 1. Deklarasi Class
    for c in [EX.Mahasiswa, EX.PMB, EX.Akademik, EX.Alumni, EX.Perusahaan]:
        g.add((c, RDF.type, OWL.Class))
        
    # 2. Deklarasi Object Property (Relasi Antar Class)
    for op in [EX.hasPMB, EX.hasAkademik, EX.hasAlumni, EX.bekerjaDi]:
        g.add((op, RDF.type, OWL.ObjectProperty))
        
    # 3. Deklarasi Data Property (Tipe Data Atribut)
    for dp in [EX.punyaNIM, EX.punyaNama, EX.asalSekolah, EX.jalurMasuk, EX.nilaiIPK, EX.statusAkademik, EX.tahunLulus, EX.gajiAwal]:
        g.add((dp, RDF.type, OWL.DatatypeProperty))
    
    # Buka data JSON hasil integrasi
    with open(INPUT_FILE, 'r') as f:
        data = json.load(f)
        
    for mhs in data['mahasiswa_terintegrasi']:
        nim = mhs['nim']
        nama = mhs.get('nama_mahasiswa', '')
        
        # URI untuk Entitas Utama (Mahasiswa)
        mhs_uri = EX[f"Mahasiswa_{nim}"]
        g.add((mhs_uri, RDF.type, EX.Mahasiswa))
        g.add((mhs_uri, EX.punyaNIM, Literal(nim, datatype=XSD.string)))
        g.add((mhs_uri, EX.punyaNama, Literal(nama, datatype=XSD.string)))
        
        # Cek dan bikin node PMB
        if 'asal_sekolah' in mhs:
            pmb_uri = EX[f"PMB_{nim}"]
            g.add((pmb_uri, RDF.type, EX.PMB))
            g.add((mhs_uri, EX.hasPMB, pmb_uri))
            g.add((pmb_uri, EX.asalSekolah, Literal(mhs['asal_sekolah'], datatype=XSD.string)))
            g.add((pmb_uri, EX.jalurMasuk, Literal(mhs['jalur_masuk'], datatype=XSD.string)))
            
        # Cek dan bikin node Akademik
        if 'ipk' in mhs:
            akd_uri = EX[f"Akademik_{nim}"]
            g.add((akd_uri, RDF.type, EX.Akademik))
            g.add((mhs_uri, EX.hasAkademik, akd_uri))
            g.add((akd_uri, EX.nilaiIPK, Literal(float(mhs['ipk']), datatype=XSD.float)))
            g.add((akd_uri, EX.statusAkademik, Literal(mhs['status_akademik'], datatype=XSD.string)))
            
        # Cek dan bikin node Alumni & Perusahaan
        if 'tahun_lulus' in mhs:
            alm_uri = EX[f"Alumni_{nim}"]
            g.add((alm_uri, RDF.type, EX.Alumni))
            g.add((mhs_uri, EX.hasAlumni, alm_uri))
            g.add((alm_uri, EX.tahunLulus, Literal(int(mhs['tahun_lulus']), datatype=XSD.integer)))
            g.add((alm_uri, EX.gajiAwal, Literal(int(mhs['gaji_awal']), datatype=XSD.integer)))
            
            # Node Perusahaan
            nama_perusahaan = mhs['perusahaan'].replace(" ", "_")
            prs_uri = EX[f"Perusahaan_{nama_perusahaan}"]
            g.add((prs_uri, RDF.type, EX.Perusahaan))
            g.add((alm_uri, EX.bekerjaDi, prs_uri))

    # Simpan jadi file model.owl
    g.serialize(destination=OUTPUT_FILE, format='xml')
    print(f"Ontology berhasil diperbarui di: {OUTPUT_FILE}")

if __name__ == "__main__":
    buat_ontology()