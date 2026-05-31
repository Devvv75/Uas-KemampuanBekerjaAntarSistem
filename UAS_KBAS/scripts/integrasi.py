import json
import xml.etree.ElementTree as ET
import os

# Deteksi otomatis folder root (UAS_KBAS) agar path file selalu benar 
# meskipun script di-run dari VSCode root ataupun dari dalam folder scripts/
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')

def baca_pmb_xml(filepath):
    tree = ET.parse(filepath)
    root = tree.getroot()
    data_pmb = {}
    
    for pendaftar in root.findall('pendaftar'):
        nim = pendaftar.find('nim').text
        data_pmb[nim] = {
            'nim': nim,
            'nama_mahasiswa': pendaftar.find('nama_mahasiswa').text,
            'asal_sekolah': pendaftar.find('asal_sekolah').text,
            'prodi_pmb': pendaftar.find('prodi').text,
            'jalur_masuk': pendaftar.find('jalur_masuk').text,
            'tahun_masuk': pendaftar.find('tahun_masuk').text
        }
    return data_pmb

def baca_akademik_json(filepath):
    with open(filepath, 'r') as f:
        data = json.load(f)
    
    data_akademik = {}
    for mhs in data.get('mahasiswa', []):
        nim = mhs.get('nim')
        # Meratakan nested dictionary "akademik" biar lebih gampang digabung
        akd = mhs.get('akademik', {})
        data_akademik[nim] = {
            'nim': nim,
            'nama_mahasiswa': mhs.get('nama_mahasiswa'),
            'prodi_akademik': mhs.get('prodi'),
            'fakultas': mhs.get('fakultas'),
            'ipk': akd.get('ipk'),
            'status_akademik': akd.get('status')
        }
    return data_akademik

def baca_alumni_xml(filepath):
    tree = ET.parse(filepath)
    root = tree.getroot()
    data_alumni = {}
    
    for alumni in root.findall('alumni'):
        nim = alumni.find('nim').text
        data_alumni[nim] = {
            'nim': nim,
            'nama_mahasiswa': alumni.find('nama_mahasiswa').text,
            'tahun_lulus': alumni.find('tahun_lulus').text,
            'pekerjaan': alumni.find('pekerjaan').text,
            'perusahaan': alumni.find('perusahaan').text,
            'gaji_awal': alumni.find('gaji_awal').text
        }
    return data_alumni

def gabung_semua_data(pmb, akademik, alumni):
    hasil_integrasi = []
    
    # Ambil semua NIM unik dari ketiga sistem
    semua_nim = set(list(pmb.keys()) + list(akademik.keys()) + list(alumni.keys()))
    
    for nim in semua_nim:
        # Inisialisasi entitas gabungan
        record_gabungan = {'nim': nim}
        
        # Gabungkan data kalau NIM tersebut eksis di sistem masing-masing
        if nim in pmb:
            record_gabungan.update(pmb[nim])
        if nim in akademik:
            # Menggunakan update() akan me-replace key yang sama (misal 'nama_mahasiswa')
            record_gabungan.update(akademik[nim])
        if nim in alumni:
            record_gabungan.update(alumni[nim])
            
        hasil_integrasi.append(record_gabungan)
        
    return hasil_integrasi

if __name__ == "__main__":
    print("Membaca data dari Data Source...")
    pmb_data = baca_pmb_xml(os.path.join(DATA_DIR, 'pmb.xml'))
    akademik_data = baca_akademik_json(os.path.join(DATA_DIR, 'akademik.json'))
    alumni_data = baca_alumni_xml(os.path.join(DATA_DIR, 'alumni.xml'))
    
    print("Memproses integrasi data...")
    data_terintegrasi = gabung_semua_data(pmb_data, akademik_data, alumni_data)
    
    # Simpan output integrasi
    output_path = os.path.join(DATA_DIR, 'hasil_integrasi.json')
    with open(output_path, 'w') as f:
        json.dump({"mahasiswa_terintegrasi": data_terintegrasi}, f, indent=4)
        
    print(f"Selesai! {len(data_terintegrasi)} entitas berhasil diintegrasikan.")
    print(f"File output tersimpan di: {output_path}")