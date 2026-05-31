# UAS Kemampuan Bekerja Antar Sistem - Data Interoperability

**Nama:** Boy Deviano
**NIM:** 2310101028
**Mata Kuliah:** Kemampuan Bekerja Antar Sistem / Sistem Basis Data
**Universitas:** Pradita University

---

##  Deskripsi Proyek
Proyek ini merupakan implementasi konsep **Data Interoperability** menggunakan teknologi Semantic Web (Ontology, RDF/OWL, dan SPARQL) untuk mengatasi masalah fragmentasi data (data silos) yang umum terjadi pada sistem institusi pendidikan. 

Proyek ini berhasil mengintegrasikan data dari tiga sistem dengan format dan struktur yang berbeda, menggunakan elemen `NIM` sebagai kunci integrasi (*primary key*):
1. **Sistem PMB (`pmb.xml`):** Menyimpan data pendaftaran (asal sekolah, jalur masuk).
2. **Sistem Akademik (`akademik.json`):** Menyimpan data mahasiswa aktif (IPK, status).
3. **Sistem Alumni (`alumni.xml`):** Menyimpan data pasca kelulusan (tahun lulus, gaji awal, tempat kerja).

##  Teknologi & Tools
* **Format Data Asal:** XML & JSON
* **Semantic Web:** RDF/OWL (Ontology)
* **Visualisasi & Validasi Model:** Protégé Desktop (HermiT Reasoner)
* **Database & Query:** Apache Jena Fuseki & SPARQL
* **Pemrosesan Data:** Python (`rdflib`)

##  Struktur Repository
Repository ini berisi seluruh *source code* dan dokumen output yang diwajibkan dalam tugas:
* `pmb.xml` & `pmb.xsd`: Dataset Sistem Penerimaan Mahasiswa Baru.
* `akademik.json`: Dataset Sistem Akademik.
* `alumni.xml` & `alumni.xsd`: Dataset Sistem Alumni.
* `model.owl`: File Ontology (RDF/OWL) hasil integrasi yang memuat Class, Object Property, Data Property, dan Instance Data.
* `LAPORAN UAS KEMAMPUAN BEKERJA ANTAR SISTEM`: Dokumen laporan berisi *screenshot* implementasi Protégé dan analisis 5 variasi eksekusi query SPARQL.

## Cara Menjalankan
1. Ekstrak dan jalankan **Apache Jena Fuseki**.
2. Buat dataset baru pada Fuseki dan *upload* file `model.owl` dari repository ini.
3. Eksekusi query SPARQL (seperti SELECT sederhana, FILTER, JOIN multi-relasi lintas class, dan kondisional regex) langsung dari antarmuka Fuseki.
4. Buka file `model.owl` menggunakan **Protégé** untuk melihat desain hierarki Class dan memvalidasi konsistensi model melalui *Reasoner*.
