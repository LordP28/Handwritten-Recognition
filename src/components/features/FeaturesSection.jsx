import { motion } from 'framer-motion';
import { FaShieldAlt, FaRocket, FaChartLine, FaMobileAlt, FaBrain } from 'react-icons/fa';

const features = [
  {
    icon: <FaBrain className="w-6 h-6" />,
    title: "IA avancée",
    description: "Notre modèle d'IA est entraîné pour reconnaître avec précision les chiffres et lettres manuscrits, même avec des styles d'écriture variés."
  },
  {
    icon: <FaRocket className="w-6 h-6" />,
    title: "Traitement rapide",
    description: "Obtenez des résultats en quelques secondes grâce à notre infrastructure optimisée pour des performances exceptionnelles."
  },
  {
    icon: <FaShieldAlt className="w-6 h-6" />,
    title: "Respect de la vie privée",
    description: "Vos données restent confidentielles. Nous ne stockons pas vos images après le traitement."
  },
  {
    icon: <FaMobileAlt className="w-6 h-6" />,
    title: "Design réactif",
    description: "Profitez d'une expérience utilisateur optimale sur tous les appareils, des mobiles aux ordinateurs de bureau."
  },
  {
    icon: <FaChartLine className="w-6 h-6" />,
    title: "Précision élevée",
    description: "Bénéficiez d'un taux de reconnaissance supérieur à 95% pour les images de bonne qualité."
  }
];

const FeaturesSection = () => {
  const container = {
    hidden: { opacity: 0 },
    show: {
      opacity: 1,
      transition: {
        staggerChildren: 0.1
      }
    }
  };

  const item = {
    hidden: { opacity: 0, y: 20 },
    show: { 
      opacity: 1, 
      y: 0,
      transition: {
        duration: 0.5
      }
    }
  };

  return (
    <section id="features" className="py-16 bg-gray-900">
      <div className="container mx-auto px-4">
        <div className="text-center mb-16">
          <motion.h2 
            className="text-4xl font-bold text-white mb-4"
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.5 }}
          >
            Pourquoi choisir notre solution ?
          </motion.h2>
          <motion.div 
            className="w-20 h-1 bg-secondary mx-auto mb-6"
            initial={{ scaleX: 0 }}
            whileInView={{ scaleX: 1 }}
            viewport={{ once: true }}
            transition={{ duration: 0.5, delay: 0.2 }}
          />
          <motion.p 
            className="text-xl text-gray-300 max-w-2xl mx-auto"
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.5, delay: 0.3 }}
          >
            Découvrez les avantages de notre technologie de reconnaissance d'écriture manuscrite de pointe.
          </motion.p>
        </div>
        
        <motion.div 
          className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8"
          variants={container}
          initial="hidden"
          whileInView="show"
          viewport={{ once: true }}
        >
          {features.map((feature, index) => (
            <motion.div 
              key={index}
              className="bg-gray-800 rounded-xl p-6 hover:bg-gray-750 transition-colors duration-300"
              variants={item}
            >
              <div className="w-12 h-12 bg-secondary/10 rounded-xl flex items-center justify-center text-secondary mb-4">
                {feature.icon}
              </div>
              <h3 className="text-xl font-semibold text-white mb-2">{feature.title}</h3>
              <p className="text-gray-400">{feature.description}</p>
            </motion.div>
          ))}
          
          {/* Carte supplémentaire pour l'API */}
          <motion.div 
            className="bg-gradient-to-br from-gray-800 to-gray-900 rounded-xl p-6 border border-gray-700"
            variants={item}
          >
            <div className="w-12 h-12 bg-secondary/10 rounded-xl flex items-center justify-center text-secondary mb-4">
              <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
              </svg>
            </div>
            <h3 className="text-xl font-semibold text-white mb-2">API Intégrée</h3>
            <p className="text-gray-400 mb-4">
              Intégrez facilement notre technologie dans vos applications grâce à notre API simple et documentée.
            </p>
            <a 
              href="#contact" 
              className="inline-flex items-center text-secondary hover:text-yellow-400 transition-colors duration-300 font-medium"
            >
              En savoir plus
              <svg className="w-4 h-4 ml-1" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
              </svg>
            </a>
          </motion.div>
        </motion.div>
      </div>
    </section>
  );
};

export default FeaturesSection;
