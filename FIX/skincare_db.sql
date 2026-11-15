-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 192.168.100.11:3306
-- Generation Time: Dec 02, 2025 at 11:15 AM
-- Server version: 11.4.5-MariaDB-log
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `casaos`
--
CREATE DATABASE IF NOT EXISTS `casaos` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE `casaos`;
--
-- Database: `skincare_db`
--
CREATE DATABASE IF NOT EXISTS `skincare_db` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE `skincare_db`;

-- --------------------------------------------------------

--
-- Table structure for table `admin_users`
--

CREATE TABLE `admin_users` (
  `id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `admin_users`
--

INSERT INTO `admin_users` (`id`, `username`, `password`) VALUES
(1, 'admin', 'admin123');

-- --------------------------------------------------------

--
-- Table structure for table `info_tipe`
--

CREATE TABLE `info_tipe` (
  `Kode` varchar(50) NOT NULL,
  `Nama_Tipe` varchar(100) NOT NULL,
  `Warna_Tema` varchar(50) NOT NULL,
  `Bahan_Aktif` text DEFAULT NULL,
  `Tips` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `info_tipe`
--

INSERT INTO `info_tipe` (`Kode`, `Nama_Tipe`, `Warna_Tema`, `Bahan_Aktif`, `Tips`) VALUES
('combo', 'Kulit Kombinasi', 'primary', 'Hyaluronic Acid, Salicylic Acid (spot), Centella Asiatica', 'Rawat T-Zone dan U-Zone secara terpisah. Gunakan produk yang ringan dan menyeimbangkan.'),
('dry', 'Kulit Kering', 'danger', 'Hyaluronic Acid, Ceramide, Squalane', 'Gunakan pelembap tebal (cream-based) dan hindari mencuci muka dengan air panas. Eksfoliasi 1-2 kali seminggu.'),
('normal', 'Kulit Normal', 'info', 'Antioksidan, Vitamin C, SPF', 'Pertahankan rutinitas dasar, hindari produk yang terlalu keras, dan gunakan tabir surya setiap hari.'),
('oily', 'Kulit Berminyak', 'warning', 'Salicylic Acid, Niacinamide, Green Tea', 'Hindari produk berbahan dasar minyak. Gunakan pelembap bertekstur gel. Lakukan double cleansing secara rutin.'),
('sensi', 'Kulit Sensitif', 'success', 'Centella Asiatica, Allantoin, Chamomile', 'Hindari pewangi dan alkohol. Lakukan patch test sebelum mencoba produk baru. Jaga agar skin barrier tetap kuat.');

-- --------------------------------------------------------

--
-- Table structure for table `pengunjung`
--

CREATE TABLE `pengunjung` (
  `id` varchar(36) NOT NULL,
  `username` varchar(100) NOT NULL,
  `waktu_akses` timestamp NOT NULL DEFAULT current_timestamp(),
  `hasil_tipe` varchar(50) DEFAULT '-',
  `gejala_dipilih` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `pengunjung`
--

INSERT INTO `pengunjung` (`id`, `username`, `waktu_akses`, `hasil_tipe`, `gejala_dipilih`) VALUES
('18471a60-75eb-4e34-9c14-87a33da2e3e5', 'miwa', '2025-12-02 08:41:04', 'KULIT KERING', 'Apakah kamu sering merasa kulitmu ketarik, kencang, atau bersisik setelah mencuci muka? | Apakah kamu sering melihat pori-pori besar, terutama di sekitar hidung? | Apakah kamu sering mengalami iritasi, kemerahan, atau gatal saat menggunakan produk baru? | Apakah area pipi (U-zone) cenderung normal/kering, tetapi T-zone berminyak?'),
('428aeba8-d81b-406c-a835-e40074e44329', 'miwa', '2025-12-02 05:59:29', 'KULIT BERMINYAK', 'Apakah wajahmu sering mengkilap (berminyak) di area T-zone (dahi, hidung, dagu)? | Apakah kamu sering merasa kulitmu ketarik, kencang, atau bersisik setelah mencuci muka? | Apakah kamu sering melihat pori-pori besar, terutama di sekitar hidung?');

-- --------------------------------------------------------

--
-- Table structure for table `pertanyaan`
--

CREATE TABLE `pertanyaan` (
  `id` int(11) NOT NULL,
  `Pertanyaan` varchar(255) NOT NULL,
  `Kategori_Kulit` varchar(50) NOT NULL,
  `Bobot` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `pertanyaan`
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
(10, 'Apakah kamu jarang mengalami masalah kulit (tidak terlalu berminyak atau kering)?', 'normal', 5),
(11, 'Apakah garis-garis halus mudah terlihat di wajah saat kamu tersenyum?', 'dry', 3),
(12, 'Apakah makeup kamu mudah luntur hanya dalam waktu 2-3 jam?', 'oily', 4),
(13, 'Apakah makeup di hidung sering luntur, tapi di pipi justru terlihat retak (crack)?', 'combo', 5),
(14, 'Apakah kulit wajah terasa panas atau perih saat terkena paparan sinar matahari langsung?', 'sensi', 4),
(15, 'Apakah tekstur kulitmu terasa kenyal dan jarang ada keluhan?', 'normal', 4);

-- --------------------------------------------------------

--
-- Table structure for table `produk`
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
-- Dumping data for table `produk`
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
(13, 'sensi', 'high', 'Cleanser', 'Gentle pH Balance Milk', '280.000'),
(14, 'dry', 'low', 'Serum', 'testing', '50.000'),
(15, 'normal', 'high', 'Night Cream', 'Revitalizing Sleeping Mask', '350.000'),
(16, 'normal', 'mid', 'Sunscreen', 'Daily UV Shield SPF 50', '135.000'),
(17, 'oily', 'low', 'Masker', 'Clay Mask Charcoal Pore Clean', '45.000'),
(18, 'oily', 'mid', 'Serum', 'Zinc & Niacinamide Serum', '145.000'),
(19, 'dry', 'low', 'Toner', 'Hydrating Rose Toner', '35.000'),
(20, 'dry', 'mid', 'Masker', 'Sheet Mask Bundle (10pcs)', '150.000'),
(21, 'combo', 'low', 'Cleanser', 'Low pH Gel Cleanser', '55.000'),
(22, 'combo', 'mid', 'Toner', 'Green Tea Balancing Toner', '160.000'),
(23, 'combo', 'high', 'Serum', 'Bifida Complex Ampoule', '410.000'),
(24, 'sensi', 'low', 'Gel', 'Shooting Aloe Vera Gel', '40.000'),
(25, 'sensi', 'high', 'Moisturizer', 'Probiotic Skin Barrier Cream', '380.000');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `admin_users`
--
ALTER TABLE `admin_users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indexes for table `info_tipe`
--
ALTER TABLE `info_tipe`
  ADD PRIMARY KEY (`Kode`);

--
-- Indexes for table `pengunjung`
--
ALTER TABLE `pengunjung`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `pertanyaan`
--
ALTER TABLE `pertanyaan`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `produk`
--
ALTER TABLE `produk`
  ADD PRIMARY KEY (`id`),
  ADD KEY `Kode` (`Kode`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `admin_users`
--
ALTER TABLE `admin_users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `pertanyaan`
--
ALTER TABLE `pertanyaan`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=21;

--
-- AUTO_INCREMENT for table `produk`
--
ALTER TABLE `produk`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=26;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `produk`
--
ALTER TABLE `produk`
  ADD CONSTRAINT `produk_ibfk_1` FOREIGN KEY (`Kode`) REFERENCES `info_tipe` (`Kode`) ON DELETE CASCADE ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
