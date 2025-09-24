-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Sep 24, 2025 at 04:47 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `health_app`
--

-- --------------------------------------------------------

--
-- Table structure for table `patients`
--

CREATE TABLE `patients` (
  `id` int(11) NOT NULL,
  `nama_lengkap` varchar(255) NOT NULL,
  `tanggal_lahir` date DEFAULT NULL,
  `alamat` text DEFAULT NULL,
  `nomor_telepon` varchar(20) DEFAULT NULL,
  `pekerjaan` varchar(100) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `patients`
--

INSERT INTO `patients` (`id`, `nama_lengkap`, `tanggal_lahir`, `alamat`, `nomor_telepon`, `pekerjaan`, `created_at`, `updated_at`) VALUES
(1, 'MUHAMMAD KHADAFI RIYADI', '2000-03-22', 'Bojongsari', '085155260322', 'pns', '2025-09-24 12:27:30', '2025-09-24 12:28:29'),
(2, 'MUHAMMAD KHADAFI RIYADI', '2000-02-12', 'Bojongsari', '085155260322', 'pns', '2025-09-24 12:29:30', '2025-09-24 12:29:30'),
(3, 'Ali Musyafa', '1990-03-23', 'Jaya Imperial Park, Cluster Imperial Terrace, Blok H No.21, Mekar Jaya, Sepatan, Tangerang Regency, Banten 15520', '085691885886', 'pns', '2025-09-24 12:30:53', '2025-09-24 12:30:53'),
(4, 'MUHAMMAD KHADAFI RIYADI', '2000-02-02', 'Bojongsari', '085155260322', 'pns', '2025-09-24 12:43:52', '2025-09-24 12:43:52'),
(5, 'Ali Musyafa', '2001-09-23', 'Jaya Imperial Park, Cluster Imperial Terrace, Blok H No.21, Mekar Jaya, Sepatan, Tangerang Regency, Banten 15520', '085691885886', 'pns', '2025-09-24 12:52:00', '2025-09-24 12:52:00'),
(6, 'anjay', '2000-01-12', 'Bojongsari', '085155260322', 'pns', '2025-09-24 13:38:39', '2025-09-24 13:38:39'),
(7, 'MUHAMMAD KHADAFI RIYADI', '2000-02-22', 'Bojongsari', '085155260322', 'pns', '2025-09-24 14:06:21', '2025-09-24 14:06:21');

-- --------------------------------------------------------

--
-- Table structure for table `predictions`
--

CREATE TABLE `predictions` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `patient_id` int(11) DEFAULT NULL,
  `username` varchar(50) DEFAULT NULL,
  `usia` int(11) NOT NULL,
  `tekanan_darah` int(11) NOT NULL,
  `kolesterol` int(11) NOT NULL,
  `gula_darah` int(11) NOT NULL,
  `bmi` decimal(5,2) NOT NULL,
  `jenis_kelamin` enum('Laki-laki','Perempuan') NOT NULL,
  `merokok` enum('Ya','Tidak') NOT NULL,
  `riwayat_keluarga` enum('Ya','Tidak') NOT NULL,
  `aktivitas_fisik` enum('Rendah','Sedang','Tinggi') NOT NULL,
  `status_stroke` enum('Ya','Tidak') NOT NULL,
  `prediction_result` varchar(50) NOT NULL,
  `prediction_probability` decimal(5,4) NOT NULL,
  `risk_level` varchar(20) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password_hash` varchar(64) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `is_admin` tinyint(1) DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `username`, `email`, `password_hash`, `created_at`, `is_admin`) VALUES
(1, 'daff', 'Muhkhadafi2309@gmail.com', '9b058d10ce4a58f4858c6959fa209e4c504e87e4441d168fa427bdd71f800ca3', '2025-09-24 11:45:14', 0),
(2, 'dr Muhammad Khadafi Riyadi S.ked', 'dafiserua3@gmail.com', '9b058d10ce4a58f4858c6959fa209e4c504e87e4441d168fa427bdd71f800ca3', '2025-09-24 12:50:42', 0),
(3, 'admin', 'admin@admin.com', '240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9', '2025-09-24 12:55:19', 1);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `patients`
--
ALTER TABLE `patients`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `predictions`
--
ALTER TABLE `predictions`
  ADD PRIMARY KEY (`id`),
  ADD KEY `patient_id` (`patient_id`),
  ADD KEY `user_id` (`user_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`),
  ADD UNIQUE KEY `email` (`email`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `patients`
--
ALTER TABLE `patients`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `predictions`
--
ALTER TABLE `predictions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=14;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `predictions`
--
ALTER TABLE `predictions`
  ADD CONSTRAINT `predictions_ibfk_1` FOREIGN KEY (`patient_id`) REFERENCES `patients` (`id`) ON DELETE SET NULL,
  ADD CONSTRAINT `predictions_ibfk_2` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
