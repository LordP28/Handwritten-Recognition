import { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import Header from './components/layout/Header';
import Footer from './components/layout/Footer';
import FileUploader from './components/features/FileUploader';
import fondImage from './assets/fond.jpg';

function App() {
  const [isLoading, setIsLoading] = useState(true);
  const [prediction, setPrediction] = useState(null);
  const [isProcessing, setIsProcessing] = useState(false);

  const handleFileUpload = async (file) => {
    console.log('File received:', file);
    setIsProcessing(true);
    setPrediction(null);
    
    try {
      // Call Flask recognition API
      const formData = new FormData();
      formData.append('file', file); // 'file' matches backend app.py
      
      const response = await fetch('http://localhost:5000/api/predict', {
        method: 'POST',
        body: formData
      });
      
      const result = await response.json();
      
      if (result.success) {
        // Determine type (digit or letter)
        const charType = result.prediction.match(/^[0-9]$/) ? 'digit' : 'letter';
        
        setPrediction({
          success: true,
          prediction: result.prediction,
          confidence: result.confidence,
          type: charType,
          topPredictions: result.top_predictions || []
        });
      } else {
        setPrediction({
          success: false,
          error: result.error || 'Prediction error'
        });
      }
    } catch (error) {
      console.error('Error processing image:', error);
      setPrediction({
        success: false,
        error: 'Unable to contact server. Make sure the Flask backend is running.'
      });
    } finally {
      setIsProcessing(false);
    }
  };

  useEffect(() => {
    // Simulate loading time
    const timer = setTimeout(() => {
      setIsLoading(false);
    }, 1500);

    return () => clearTimeout(timer);
  }, []);

  if (isLoading) {
    return (
      <div className="fixed inset-0 bg-primary-dark/100 flex items-center justify-center">
        <div className="text-center">
          <div className="w-16 h-16 border-4 border-secondary border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
          <h2 className="text-2xl font-bold text-white">Loading...</h2>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen flex flex-col bg-primary">
      <Header />
      
      <main className="flex-grow pt-20">
        {/* Hero Section */}
        <section id="home" className="relative overflow-hidden min-h-screen flex items-center">
          {/* Background Image */}
          <div 
            className="absolute inset-0 z-0 bg-cover bg-center bg-no-repeat"
            style={{ backgroundImage: `url(${fondImage})` }}
          ></div>
          {/* Dark Overlay */}
          <div className="absolute inset-0 z-0 bg-black/60"></div>
          
          <div className="container mx-auto px-4 z-10 py-20">
            <div className="max-w-4xl mx-auto text-center">
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6 }}
                className="inline-block px-4 py-2 mb-6 text-sm font-medium text-secondary bg-secondary/10 rounded-full"
              >
                Advanced AI Technology
              </motion.div>
              
              <motion.h1 
                className="text-5xl md:text-7xl font-bold text-white mb-6 leading-tight"
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: 0.1 }}
              >
                AI Handwriting Recognition
              </motion.h1>
              
              <motion.p 
                className="text-xl text-gray-300 mb-10 max-w-2xl mx-auto"
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: 0.2 }}
              >
                Discover the power of AI to identify handwritten digits and letters with exceptional accuracy.
              </motion.p>
              
              <motion.div 
                className="flex flex-col sm:flex-row justify-center gap-4"
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: 0.3 }}
              >
                <a 
                  href="#demo" 
                  className="btn btn-primary px-8 py-4 text-lg font-semibold"
                >
                  Try Now
                </a>
                <a 
                  href="#features" 
                  className="btn btn-secondary px-8 py-4 text-lg font-semibold"
                >
                  Learn More
                </a>
              </motion.div>
            </div>
          </div>
          
          <div className="absolute bottom-10 left-1/2 transform -translate-x-1/2">
            <motion.div
              animate={{
                y: [0, 10, 0],
              }}
              transition={{
                duration: 1.5,
                repeat: Infinity,
                repeatType: 'loop',
              }}
              className="text-gray-400"
            >
              <svg className="w-8 h-8 mx-auto" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 14l-7 7m0 0l-7-7m7 7V3" />
              </svg>
              <span className="text-sm block mt-1">Scroll down</span>
            </motion.div>
          </div>
        </section>
        
        {/* Features Section */}
        <section id="features" className="py-20 bg-gray-900">
          <div className="container mx-auto px-4">
            <div className="text-center mb-16">
              <h2 className="text-4xl font-bold text-white mb-4">Key Features</h2>
              <div className="w-20 h-1 bg-secondary mx-auto mb-6"></div>
              <p className="text-xl text-gray-300 max-w-2xl mx-auto">
                Discover what makes our handwriting recognition solution unique and powerful.
              </p>
            </div>
            
            <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
              {[
                {
                  icon: (
                    <svg className="w-12 h-12 text-secondary" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 3v2m6-2v2M9 19v2m6-2v2M5 9H3m2 6h2m7-6h8m0 0h-2m2 6h-2M7 19h10a2 2 0 002-2V7a2 2 0 00-2-2H7a2 2 0 00-2 2v10a2 2 0 002 2z" />
                    </svg>
                  ),
                  title: 'Accurate Recognition',
                  description: 'Our advanced algorithm accurately identifies handwritten digits and letters, even with varied writing styles.'
                },
                {
                  icon: (
                    <svg className="w-12 h-12 text-secondary" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
                    </svg>
                  ),
                  title: 'Fast Processing',
                  'description': 'Get real-time results thanks to our technology optimized for exceptional performance.'
                },
                {
                  icon: (
                    <svg className="w-12 h-12 text-secondary" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
                    </svg>
                  ),
                  title: 'Secure & Private',
                  'description': 'Your data remains confidential. We do not store your images after processing.'
                }
              ].map((feature, index) => (
                <motion.div 
                  key={index}
                  className="bg-gray-800 p-8 rounded-xl hover:bg-gray-750 transition-colors duration-300"
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true }}
                  transition={{ duration: 0.5, delay: index * 0.1 }}
                >
                  <div className="w-16 h-16 bg-gray-700 rounded-lg flex items-center justify-center mb-6 mx-auto">
                    {feature.icon}
                  </div>
                  <h3 className="text-xl font-bold text-white mb-3 text-center">{feature.title}</h3>
                  <p className="text-gray-300 text-center">{feature.description}</p>
                </motion.div>
              ))}
            </div>
          </div>
        </section>
        
        {/* Demo Section */}
        <section id="demo" className="py-20">
          <div className="container mx-auto px-4">
            <div className="text-center mb-16">
              <h2 className="text-4xl font-bold text-white mb-4">Try It Now</h2>
              <div className="w-20 h-1 bg-secondary mx-auto mb-6"></div>
              <p className="text-xl text-black max-w-2xl mx-auto">
                Upload an image of a handwritten digit or letter and see our AI in action.
              </p>
            </div>
            
            <div className="max-w-4xl mx-auto bg-gray-900 rounded-xl overflow-hidden shadow-2xl">
              <div className="p-8">
                <FileUploader onFileUpload={handleFileUpload} />
                
                <div className="mt-8">
                  <h3 className="text-xl font-semibold text-white mb-4">Result</h3>
                  <div className="bg-gray-800 rounded-lg p-6 min-h-40 flex items-center justify-center">
                    {isProcessing ? (
                      <div className="text-center">
                        <div className="w-12 h-12 border-4 border-secondary border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
                        <p className="text-gray-300">Analyzing...</p>
                      </div>
                    ) : prediction ? (
                      prediction.success ? (
                        <div className="text-center w-full">
                          <div className="text-6xl font-bold text-white mb-3">{prediction.prediction}</div>
                          <div className="flex items-center justify-center gap-4 mb-6">
                            <span className={`px-3 py-1 rounded-full text-sm font-medium ${
                              prediction.type === 'digit' 
                                ? 'bg-blue-500/20 text-blue-400' 
                                : 'bg-green-500/20 text-green-400'
                            }`}>
                              {prediction.type === 'digit' ? 'Digit' : 'Letter'}
                            </span>
                            <span className="text-gray-400">
                              Confidence: {Math.round(prediction.confidence * 100)}%
                            </span>
                          </div>
                          
                          {/* Top 5 prédictions */}
                          {prediction.topPredictions && prediction.topPredictions.length > 1 && (
                            <div className="mt-4 pt-4 border-t border-gray-700">
                              <p className="text-sm text-gray-400 mb-3">Other possibilities:</p>
                              <div className="flex justify-center gap-2 flex-wrap">
                                {prediction.topPredictions.slice(1, 5).map((pred, idx) => (
                                  <span 
                                    key={idx} 
                                    className="px-3 py-1 bg-gray-700 rounded-lg text-sm"
                                  >
                                    <span className="text-white font-medium">{pred.character}</span>
                                    <span className="text-gray-400 ml-1">
                                      {Math.round(pred.confidence * 100)}%
                                    </span>
                                  </span>
                                ))}
                              </div>
                            </div>
                          )}
                        </div>
                      ) : (
                        <div className="text-center">
                          <div className="text-red-400 mb-2">
                            <svg className="w-12 h-12 mx-auto" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                            </svg>
                          </div>
                          <p className="text-red-400">{prediction.error}</p>
                        </div>
                      )
                    ) : (
                      <p className="text-gray-400">Prediction result will appear here</p>
                    )}
                  </div>
                </div>
              </div>
            </div>
          </div>
        </section>
        
        {/* CTA Section */}
        <section className="py-20 bg-gradient-to-r from-gray-900 to-gray-800">
          <div className="container mx-auto px-4 text-center">
            <h2 className="text-4xl font-bold text-white mb-6">Ready to try our solution?</h2>
            <p className="text-xl text-gray-300 mb-8 max-w-2xl mx-auto">
              Discover the power of AI handwriting recognition today.
            </p>
            <a 
              href="#demo" 
              className="btn btn-primary px-8 py-4 text-lg font-semibold inline-block"
            >
              Try for Free
            </a>
          </div>
        </section>
      </main>
      
      <Footer />
    </div>
  );
}

export default App;
