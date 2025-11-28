import { motion } from 'framer-motion';
import { FaInfoCircle, FaCheckCircle, FaTimesCircle } from 'react-icons/fa';

const PredictionResult = ({ prediction, confidence, loading, error }) => {
  // Function to determine color based on confidence level
  const getConfidenceColor = (conf) => {
    if (conf >= 0.9) return 'text-green-400';
    if (conf >= 0.7) return 'text-yellow-400';
    return 'text-red-400';
  };

  // Function to format confidence percentage
  const formatConfidence = (conf) => {
    return Math.round(conf * 100);
  };

  // Component animation
  const containerVariants = {
    hidden: { opacity: 0, y: 20 },
    visible: {
      opacity: 1,
      y: 0,
      transition: {
        duration: 0.5,
        ease: 'easeOut'
      }
    }
  };

  return (
    <motion.div 
      className="w-full bg-gray-900 rounded-xl p-6 shadow-lg"
      variants={containerVariants}
      initial="hidden"
      animate="visible"
    >
      <h3 className="text-xl font-semibold text-white mb-4 flex items-center">
        <FaInfoCircle className="mr-2 text-secondary" />
        Prediction Result
      </h3>
      
      {loading ? (
        <div className="py-8">
          <div className="flex flex-col items-center">
            <div className="w-12 h-12 border-4 border-secondary border-t-transparent rounded-full animate-spin mb-4"></div>
            <p className="text-gray-300">Analyzing...</p>
          </div>
        </div>
      ) : error ? (
        <div className="bg-red-900/30 border border-red-700 rounded-lg p-4">
          <div className="flex items-start">
            <FaTimesCircle className="text-red-500 text-xl mt-0.5 mr-2 flex-shrink-0" />
            <div>
              <h4 className="font-medium text-red-300">Analysis Error</h4>
              <p className="text-sm text-red-400 mt-1">
                {error.message || 'An error occurred while processing the image. Please try again with another image.'}
              </p>
            </div>
          </div>
        </div>
      ) : prediction ? (
        <div className="space-y-6">
          <div className="bg-gray-800 rounded-lg p-4">
            <div className="flex justify-between items-center mb-2">
              <span className="text-gray-400">Identified character:</span>
              <span className="text-3xl font-bold text-white">{prediction}</span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-gray-400">Confidence level:</span>
              <div className="flex items-center">
                <span className={`text-lg font-semibold ${getConfidenceColor(confidence)}`}>
                  {formatConfidence(confidence)}%
                </span>
              </div>
            </div>
            <div className="mt-3 w-full bg-gray-700 rounded-full h-2.5">
              <div 
                className={`h-2.5 rounded-full ${getConfidenceColor(confidence).replace('text-', 'bg-')}`}
                style={{ width: `${formatConfidence(confidence)}%` }}
              ></div>
            </div>
          </div>
          
          <div className="bg-gray-800/50 rounded-lg p-4 border border-gray-700">
            <h4 className="text-sm font-medium text-gray-300 mb-2">Interpretation:</h4>
            <p className="text-sm text-gray-400">
              Our model is {formatConfidence(confidence)}% confident this is the character "{prediction}".
              {confidence < 0.7 && (
                <span className="block mt-2 text-yellow-400">
                  Note: Confidence is moderate. Try with a clearer image for better accuracy.
                </span>
              )}
            </p>
          </div>
          
          <div className="bg-gray-800/50 rounded-lg p-4 border border-gray-700">
            <h4 className="text-sm font-medium text-gray-300 mb-2">Tips for better results:</h4>
            <ul className="text-sm text-gray-400 space-y-1.5">
              <li className="flex items-start">
                <FaCheckCircle className="text-green-400 mt-1 mr-2 flex-shrink-0" />
                <span>Use a clear, well-lit image</span>
              </li>
              <li className="flex items-start">
                <FaCheckCircle className="text-green-400 mt-1 mr-2 flex-shrink-0" />
                <span>Write the character in the center of the image</span>
              </li>
              <li className="flex items-start">
                <FaCheckCircle className="text-green-400 mt-1 mr-2 flex-shrink-0" />
                <span>Avoid complex backgrounds</span>
              </li>
            </ul>
          </div>
        </div>
      ) : (
        <div className="py-8 text-center">
          <div className="bg-gray-800/50 rounded-full w-16 h-16 flex items-center justify-center mx-auto mb-4">
            <FaInfoCircle className="text-gray-500 text-2xl" />
          </div>
          <p className="text-gray-400">
            Upload an image of a handwritten digit or letter to see the analysis results.
          </p>
        </div>
      )}
    </motion.div>
  );
};

export default PredictionResult;
