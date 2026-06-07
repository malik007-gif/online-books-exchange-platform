-- phpMyAdmin SQL Dump
-- version 4.0.9
-- http://www.phpmyadmin.net
--
-- Host: 127.0.0.1
-- Generation Time: Jun 08, 2025 at 05:46 PM
-- Server version: 5.6.14
-- PHP Version: 5.5.6

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Database: `books_exchange`
--

-- --------------------------------------------------------

--
-- Table structure for table `admin`
--

CREATE TABLE IF NOT EXISTS `admin` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB  DEFAULT CHARSET=utf8mb4 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `admin`
--

INSERT INTO `admin` (`id`, `name`, `password`) VALUES
(1, 'admin', '$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW');

-- --------------------------------------------------------

--
-- Table structure for table `books`
--

CREATE TABLE IF NOT EXISTS `books` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `title` varchar(255) NOT NULL,
  `author` varchar(100) NOT NULL,
  `price` decimal(10,2) NOT NULL,
  `condition` enum('New','Like New','Very Good','Good','Fair','Poor') NOT NULL,
  `genre` varchar(50) NOT NULL,
  `description` text,
  `status` varchar(32) DEFAULT NULL,
  `cover_path` text,
  `seller_id` int(11) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `seller_id` (`seller_id`)
) ENGINE=InnoDB  DEFAULT CHARSET=utf8mb4 AUTO_INCREMENT=21 ;

--
-- Dumping data for table `books`
--

INSERT INTO `books` (`id`, `title`, `author`, `price`, `condition`, `genre`, `description`, `status`, `cover_path`, `seller_id`, `created_at`) VALUES
(1, 'To Kill a Mockingbird', 'Harper Lee', '12.99', 'Very Good', 'Fiction', 'Classic novel about racial injustice in the American South. Light wear on cover but pages are clean and unmarked.', 'Available', 'upload/to_kill_a_mockingbird.jpg', 2, '2025-06-01 14:41:18'),
(2, 'A Brief History of Humankind', 'Yuval Noah Harari', '15.50', 'Like New', 'Non-Fiction', 'Explores the history of human species. Looks brand new, only read once.', 'Available', 'upload/sapiens.jpg', 3, '2025-06-01 14:41:18'),
(3, 'Gone Girl', 'Gillian Flynn', '8.75', 'Good', 'Mystery', 'Psychological thriller with some underlining in first few chapters but otherwise in good condition.', 'Available', 'upload/gone_girl.jpg', 4, '2025-06-01 14:41:18'),
(4, 'Dune', 'Frank Herbert', '18.25', 'Fair', 'Science Fiction', 'Classic sci-fi novel. Cover has some wear and spine is creased but all pages intact.', 'Reserved', 'upload/dune.jpg', 2, '2025-06-01 14:41:18'),
(5, 'The Hobbit', 'J.R.R. Tolkien', '10.00', 'Very Good', 'Fantasy', 'Fantasy adventure classic. Minor shelf wear but excellent condition overall.', 'Available', 'upload/hobbit.jpg', 5, '2025-06-01 14:41:18'),
(6, 'Pride and Prejudice', 'Jane Austen', '9.99', 'New', 'Romance', 'Brand new copy of the classic romance novel. Never read.', 'Reserved', 'upload/pride_prejudice.jpg', 3, '2025-06-01 14:41:18'),
(7, 'Steve Jobs', 'Walter Isaacson', '14.95', 'Good', 'Biography', 'Biography of Apple co-founder. Some highlighting but otherwise good reading copy.', 'Available', 'upload/steve_jobs.jpg', 4, '2025-06-01 14:41:18'),
(8, 'The Guns of August', 'Barbara W. Tuchman', '11.25', 'Like New', 'History', 'Pulitzer-winning history of WWI. Almost new condition.', 'Available', 'upload/guns_august.jpg', 2, '2025-06-01 14:41:18'),
(9, 'A Brief History of Time', 'Stephen Hawking', '13.50', 'Fair', 'Science', 'Landmark science book. Cover shows wear but content is perfect.', 'Available', 'upload/brief_history_time.jpg', 5, '2025-06-01 14:41:18'),
(10, 'Atomic Habits', 'James Clear', '12.00', 'New', 'Self-Help', 'New copy of the popular habit-forming guide. Still in shrink wrap.', 'Available', 'upload/atomic_habits.jpg', 3, '2025-06-01 14:41:18'),
(11, 'The Lean Startup', 'Eric Ries', '16.75', 'Very Good', 'Business', 'Innovative business methodology. Light shelf wear only.', 'Available', 'upload/lean_startup.jpg', 4, '2025-06-01 14:41:18'),
(12, 'Harry Potter and the Sorcerer''s Stone', 'J.K. Rowling', '7.99', 'Good', 'Children', 'First Harry Potter book. Some wear on edges but complete and readable.', 'Available', 'upload/harry_potter.jpg', 5, '2025-06-01 14:41:18');

-- --------------------------------------------------------

--
-- Table structure for table `contact`
--

CREATE TABLE IF NOT EXISTS `contact` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `subject` varchar(255) NOT NULL,
  `message` text NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=utf8mb4 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `contact`
--

INSERT INTO `contact` (`id`, `name`, `email`, `subject`, `message`, `created_at`) VALUES
(1, 'Muhammad Waqas', 'mwaqas2526@gmail.com', 'test', 'd', '2025-06-08 05:41:49');

-- --------------------------------------------------------

--
-- Table structure for table `feedback`
--

CREATE TABLE IF NOT EXISTS `feedback` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `rating` int(11) NOT NULL,
  `comment` text,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 AUTO_INCREMENT=1 ;

-- --------------------------------------------------------

--
-- Table structure for table `messages`
--

CREATE TABLE IF NOT EXISTS `messages` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `sender_id` int(11) NOT NULL,
  `receiver_id` int(11) NOT NULL,
  `message` text NOT NULL,
  `timestamp` datetime NOT NULL,
  PRIMARY KEY (`id`),
  KEY `sender_id` (`sender_id`),
  KEY `receiver_id` (`receiver_id`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=5 ;

--
-- Dumping data for table `messages`
--

INSERT INTO `messages` (`id`, `sender_id`, `receiver_id`, `message`, `timestamp`) VALUES
(1, 1, 2, 'hi', '2025-06-08 10:32:12'),
(2, 1, 2, 'hello', '2025-06-08 10:34:28'),
(3, 2, 1, 'yes', '2025-06-08 19:48:19'),
(4, 2, 1, 'yes', '2025-06-08 19:48:52');

-- --------------------------------------------------------

--
-- Table structure for table `orders`
--

CREATE TABLE IF NOT EXISTS `orders` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `status` varchar(32) NOT NULL DEFAULT 'Pending',
  `user_id` int(11) NOT NULL,
  `book_id` int(11) NOT NULL,
  `full_name` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `phone` varchar(15) NOT NULL,
  `province` varchar(50) NOT NULL,
  `city` varchar(100) NOT NULL,
  `address` text NOT NULL,
  `payment_mode` varchar(20) NOT NULL,
  `bank` varchar(100) DEFAULT NULL,
  `bank_account` varchar(20) DEFAULT NULL,
  `mobile_account` varchar(20) DEFAULT NULL,
  `price` decimal(10,2) NOT NULL,
  `order_date` datetime DEFAULT CURRENT_TIMESTAMP,
  `seller_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `book_id` (`book_id`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=4 ;

--
-- Dumping data for table `orders`
--

INSERT INTO `orders` (`id`, `status`, `user_id`, `book_id`, `full_name`, `email`, `phone`, `province`, `city`, `address`, `payment_mode`, `bank`, `bank_account`, `mobile_account`, `price`, `order_date`, `seller_id`) VALUES
(2, 'delivered', 1, 4, 'Umar', 'umar@gmail.com', '03335555633', 'Islamabad', 'Islamabad Capital Territory', 'National Institute of Health\r\nChak shahzad Park Road Islamabad', '', NULL, NULL, NULL, '0.00', '2025-06-02 23:11:30', 2),
(3, 'delivered', 1, 6, 'Umar', 'umar@gmail.com', '03002526530', 'Punjab', 'Sahiwal', 'Chak No 2 10 L', '', NULL, NULL, NULL, '0.00', '2025-06-08 20:20:33', 2);

-- --------------------------------------------------------

--
-- Table structure for table `reviews`
--

CREATE TABLE IF NOT EXISTS `reviews` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `order_id` int(11) DEFAULT NULL,
  `book_id` int(11) DEFAULT NULL,
  `reviewer_id` int(11) DEFAULT NULL,
  `owner_id` int(11) DEFAULT NULL,
  `review_text` text,
  `rating` int(11) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `reviews`
--

INSERT INTO `reviews` (`id`, `order_id`, `book_id`, `reviewer_id`, `owner_id`, `review_text`, `rating`, `created_at`) VALUES
(1, 2, 1, 1, 4, 'good', 4, '2025-06-08 14:12:24');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE IF NOT EXISTS `users` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `full_name` varchar(100) NOT NULL,
  `user_name` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL,
  `city` varchar(50) NOT NULL,
  `email` varchar(100) NOT NULL,
  `role` varchar(32) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `user_type` enum('seeker','owner') NOT NULL DEFAULT 'seeker',
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`),
  UNIQUE KEY `user_name` (`user_name`)
) ENGINE=InnoDB  DEFAULT CHARSET=utf8mb4 AUTO_INCREMENT=3 ;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `full_name`, `user_name`, `password`, `city`, `email`, `role`, `created_at`, `user_type`) VALUES
(1, 'Umar', 'umar123', 'scrypt:32768:8:1$CmCfxhFTBlPV6xIZ$113e3942dfe10b21919de0066623c276c33866729fb9d596aa68a65da94e1daecb555fe62a256c8a4512d03028da559e6f99602905516d90e33f6645e9e86fc8', 'Sahiwal', 'umar@gmail.com', 'user', '2025-06-01 19:26:32', 'seeker'),
(2, 'Ali', 'Raza123', 'scrypt:32768:8:1$bmFkZhx6w0YnhB4O$611416b0cbccb5a40211762ac9a58e0cf1e3f44bae7b922b32c5b04c19955713c238abaf7ad998b567eebff996d6974fcbc473fde19f73dd041455cc83a9780b', 'Karachi', 'ali@gmail.com', 'user', '2025-06-02 19:32:54', 'owner');

-- --------------------------------------------------------

--
-- Table structure for table `wishlist`
--

CREATE TABLE IF NOT EXISTS `wishlist` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `title` varchar(255) DEFAULT NULL,
  `author` varchar(255) DEFAULT NULL,
  `genre` varchar(100) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=3 ;

--
-- Dumping data for table `wishlist`
--

INSERT INTO `wishlist` (`id`, `user_id`, `title`, `author`, `genre`, `created_at`) VALUES
(2, 1, 'The Hobbit', 'J.R.R. Tolkien', 'Fantasy', '2025-06-02 19:04:40');

--
-- Constraints for dumped tables
--

--
-- Constraints for table `feedback`
--
ALTER TABLE `feedback`
  ADD CONSTRAINT `feedback_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`);

--
-- Constraints for table `messages`
--
ALTER TABLE `messages`
  ADD CONSTRAINT `messages_ibfk_1` FOREIGN KEY (`sender_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `messages_ibfk_2` FOREIGN KEY (`receiver_id`) REFERENCES `users` (`id`);

--
-- Constraints for table `orders`
--
ALTER TABLE `orders`
  ADD CONSTRAINT `orders_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `orders_ibfk_2` FOREIGN KEY (`book_id`) REFERENCES `books` (`id`);

--
-- Constraints for table `wishlist`
--
ALTER TABLE `wishlist`
  ADD CONSTRAINT `wishlist_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`);

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
