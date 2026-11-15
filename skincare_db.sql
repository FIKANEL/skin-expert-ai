-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Waktu pembuatan: 26 Nov 2025 pada 13.55
-- Versi server: 10.4.32-MariaDB
-- Versi PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `skincare_db`
--

-- --------------------------------------------------------

--
-- Struktur dari tabel `info_tipe`
--

CREATE TABLE `info_tipe` (
  `Kode` varchar(50) NOT NULL,
  `Nama_Tipe` varchar(100) NOT NULL,
  `Warna_Tema` varchar(50) NOT NULL,
  `Bahan_Aktif` text DEFAULT NULL,
  `Tips` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `info_tipe`
--

INSERT INTO `info_tipe` (`Kode`, `Nama_Tipe`, `Warna_Tema`, `Bahan_Aktif`, `Tips`) VALUES
('combo', 'Kulit Kombinasi', 'primary', 'Hyaluronic Acid, Salicylic Acid (spot), Centella Asiatica', 'Rawat T-Zone dan U-Zone secara terpisah. Gunakan produk yang ringan dan menyeimbangkan.'),
('dry', 'Kulit Kering', 'danger', 'Hyaluronic Acid, Ceramide, Squalane', 'Gunakan pelembap tebal (cream-based) dan hindari mencuci muka dengan air panas. Eksfoliasi 1-2 kali seminggu.'),
('normal', 'Kulit Normal', 'info', 'Antioksidan, Vitamin C, SPF', 'Pertahankan rutinitas dasar, hindari produk yang terlalu keras, dan gunakan tabir surya setiap hari.'),
('oily', 'Kulit Berminyak', 'warning', 'Salicylic Acid, Niacinamide, Green Tea', 'Hindari produk berbahan dasar minyak. Gunakan pelembap bertekstur gel. Lakukan double cleansing secara rutin.'),
('sensi', 'Kulit Sensitif', 'success', 'Centella Asiatica, Allantoin, Chamomile', 'Hindari pewangi dan alkohol. Lakukan patch test sebelum mencoba produk baru. Jaga agar skin barrier tetap kuat.');

-- --------------------------------------------------------

--
-- Struktur dari tabel `pertanyaan`
--

CREATE TABLE `pertanyaan` (
  `id` int(11) NOT NULL,
  `Pertanyaan` varchar(255) NOT NULL,
  `Kategori_Kulit` varchar(50) NOT NULL,
  `Bobot` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `pertanyaan`
--

INSERT INTO `pertanyaan` (`id`, `Pertanyaan`, `Kategori_Kulit`, `Bobot`) VALUES
(1, 'Apakah wajahmu sering mengkilap (berminyak) di area T-zone (dahi, hidung, dagu)?', 'oily', 5),
(2, 'Apakah kamu sering merasa kulitmu ketarik, kencang, atau bersisik setelah mencuci muka?', 'dry', 5),
(3, 'Apakah kamu sering melihat pori-pori besar, terutama di sekitar hidung?', 'oily', 4),
(4, 'Apakah kulitmu tampak kusam, kurang elastis, dan terasa kasar?', 'dry', 4),
(5, 'Apakah kamu sering mengalami iritasi, kemerahan, atau gatal saat menggunakan produk baru?', 'sensi', 5),
(6, 'Apakah area pipi (U-zone) cenderung normal/kering, tetapi T-zone berminyak?', 'combo', 5),
(7, 'Apakah kamu sering mengalami jerawat meradang atau komedo (blackheads/whiteheads)?', 'oily', 3),
(8, 'Apakah kamu sering memiliki kulit pecah-pecah di area tertentu (misal: sekitar mulut/mata)?', 'dry', 3),
(9, 'Apakah reaksi kulitmu sangat cepat terhadap perubahan cuaca (misal: panas/dingin)?', 'sensi', 4),
(10, 'Apakah kamu jarang mengalami masalah kulit (tidak terlalu berminyak atau kering)?', 'normal', 5);

-- --------------------------------------------------------

--
-- Struktur dari tabel `produk`
--

CREATE TABLE `produk` (
  `id` int(11) NOT NULL,
  `Kode` varchar(50) NOT NULL,
  `Budget` varchar(10) NOT NULL,
  `Jenis_Produk` varchar(100) NOT NULL,
  `Nama_Produk` varchar(255) NOT NULL,
  `Harga` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `produk`
--

INSERT INTO `produk` (`id`, `Kode`, `Budget`, `Jenis_Produk`, `Nama_Produk`, `Harga`) VALUES
(1, 'normal', 'low', 'Moisturizer', 'Hydrating Gel Normal Skin', '45.000'),
(2, 'normal', 'mid', 'Serum', 'Vitamin C Brightening Serum', '150.000'),
(3, 'oily', 'low', 'Toner', 'Witch Hazel Balancing Toner', '55.000'),
(4, 'oily', 'mid', 'Cleanser', 'Salicylic Foam Wash', '120.000'),
(5, 'oily', 'high', 'Moisturizer', 'Niacinamide Oil Control Gel', '350.000'),
(6, 'dry', 'low', 'Facial Wash', 'Creamy Hydration Cleanser', '60.000'),
(7, 'dry', 'mid', 'Pelembap', 'Ceramide Barrier Cream', '220.000'),
(8, 'dry', 'high', 'Serum', 'Squalane Rich Face Oil', '450.000'),
(9, 'combo', 'mid', 'Essence', 'Centella Calming Essence', '180.000'),
(10, 'combo', 'high', 'Sunscreen', 'Matte-Dewy SPF 50+', '310.000'),
(11, 'sensi', 'low', 'Sunscreen', 'Calming Mineral SPF', '90.000'),
(12, 'sensi', 'mid', 'Moisturizer', 'Allantoin Barrier Repair', '195.000'),
(13, 'sensi', 'high', 'Cleanser', 'Gentle pH Balance Milk', '280.000');

--
-- Indexes for dumped tables
--

--
-- Indeks untuk tabel `info_tipe`
--
ALTER TABLE `info_tipe`
  ADD PRIMARY KEY (`Kode`);

--
-- Indeks untuk tabel `pertanyaan`
--
ALTER TABLE `pertanyaan`
  ADD PRIMARY KEY (`id`);

--
-- Indeks untuk tabel `produk`
--
ALTER TABLE `produk`
  ADD PRIMARY KEY (`id`),
  ADD KEY `Kode` (`Kode`);

--
-- AUTO_INCREMENT untuk tabel yang dibuang
--

--
-- AUTO_INCREMENT untuk tabel `pertanyaan`
--
ALTER TABLE `pertanyaan`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT untuk tabel `produk`
--
ALTER TABLE `produk`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=14;

--
-- Ketidakleluasaan untuk tabel pelimpahan (Dumped Tables)
--

--
-- Ketidakleluasaan untuk tabel `produk`
--
ALTER TABLE `produk`
  ADD CONSTRAINT `produk_ibfk_1` FOREIGN KEY (`Kode`) REFERENCES `info_tipe` (`Kode`) ON DELETE CASCADE ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
