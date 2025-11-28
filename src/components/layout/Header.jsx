import { motion } from 'framer-motion';
import { useState, useEffect } from 'react';
import { FaGithub, FaLinkedin, FaMoon, FaSun } from 'react-icons/fa';
import logoImage from '../../assets/logo.svg';

const Header = () => {
  const [isDarkMode, setIsDarkMode] = useState(true);
  const [scrolled, setScrolled] = useState(false);

  useEffect(() => {
    const handleScroll = () => {
      const isScrolled = window.scrollY > 10;
      if (isScrolled !== scrolled) {
        setScrolled(isScrolled);
      }
    };

    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, [scrolled]);

  const toggleDarkMode = () => {
    setIsDarkMode(!isDarkMode);
    document.documentElement.classList.toggle('dark', !isDarkMode);
  };

  return (
    <header 
      className={`fixed w-full z-50 transition-all duration-300 ${
        scrolled ? 'bg-primary-dark/90 backdrop-blur-md py-3 shadow-lg' : 'bg-transparent py-4'
      }`}
    >
      <div className="container mx-auto px-4 flex justify-between items-center">
        <motion.div 
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.5 }}
          className="flex items-center space-x-2"
        >
          <img src={logoImage} alt="Logo" className="w-14 h-14" />
          <h1 className="text-2xl font-bold bg-gradient-to-r from-secondary to-yellow-300 bg-clip-text text-transparent">
            HandWritten AI
          </h1>
        </motion.div>

        <nav className="hidden md:flex items-center space-x-8">
          <a href="#home" className="text-text hover:text-secondary transition-colors duration-300">
            Home
          </a>
          <a href="#features" className="text-text hover:text-secondary transition-colors duration-300">
            Features
          </a>
          <a href="#demo" className="text-text hover:text-secondary transition-colors duration-300">
            Demo
          </a>
          <a href="#contact" className="text-text hover:text-secondary transition-colors duration-300">
            Contact
          </a>
        </nav>

        <div className="flex items-center space-x-4">
          <button
            onClick={toggleDarkMode}
            className="p-2 rounded-full hover:bg-accent/20 transition-colors duration-300 text-text"
            aria-label={isDarkMode ? 'Switch to light mode' : 'Switch to dark mode'}
          >
            {isDarkMode ? <FaSun className="w-5 h-5" /> : <FaMoon className="w-5 h-5" />}
          </button>
          
          <a 
            href="https://github.com/LordP28/Handwritten-Recognition" 
            target="_blank" 
            rel="noopener noreferrer"
            className="p-2 rounded-full hover:bg-accent/20 transition-colors duration-300 text-text"
            aria-label="GitHub"
          >
            <FaGithub className="w-5 h-5" />
          </a>
          
          <button className="btn btn-primary hidden md:inline-flex items-center">
            Try Now
          </button>
        </div>
      </div>
    </header>
  );
};

export default Header;
