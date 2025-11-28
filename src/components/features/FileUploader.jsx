import { useState, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { FaUpload, FaTimes, FaCheck, FaImage } from 'react-icons/fa';

const FileUploader = ({ onFileUpload }) => {
  const [preview, setPreview] = useState(null);
  const [isDragging, setIsDragging] = useState(false);
  const [uploadStatus, setUploadStatus] = useState('idle'); // 'idle', 'uploading', 'success', 'error'
  const [error, setError] = useState(null);

  const processFile = (file) => {
    // Check file type
    if (!file.type.match('image.*')) {
      setError('Please upload a valid image file (JPEG, PNG, etc.)');
      return false;
    }

    // Check file size (max 5MB)
    if (file.size > 5 * 1024 * 1024) {
      setError('File size must not exceed 5MB');
      return false;
    }

    setError(null);
    return true;
  };

  const onDrop = useCallback((acceptedFiles, rejectedFiles) => {
    setError(null);
    
    if (rejectedFiles && rejectedFiles.length > 0) {
      const rejection = rejectedFiles[0];
      if (rejection.errors[0].code === 'file-invalid-type') {
        setError('Unsupported file type. Please use an image (JPEG, PNG)');
      } else if (rejection.errors[0].code === 'file-too-large') {
        setError('File is too large (max 5MB)');
      } else {
        setError('Error uploading file');
      }
      return;
    }

    const file = acceptedFiles[0];
    if (file && processFile(file)) {
      // Create image preview
      const reader = new FileReader();
      reader.onload = () => {
        setPreview(reader.result);
        
        // Call callback function with file
        if (onFileUpload) {
          setUploadStatus('uploading');
          // Simulate upload
          setTimeout(() => {
            onFileUpload(file);
            setUploadStatus('success');
            // Reset status after 3 seconds
            setTimeout(() => setUploadStatus('idle'), 3000);
          }, 1500);
        }
      };
      reader.onerror = () => {
        setError('Error reading file');
      };
      reader.readAsDataURL(file);
    }
  }, [onFileUpload]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'image/*': ['.jpeg', '.jpg', '.png']
    },
    maxFiles: 1,
    maxSize: 5 * 1024 * 1024, // 5MB
    onDragEnter: () => setIsDragging(true),
    onDragLeave: () => setIsDragging(false),
    onDropRejected: () => {
      setIsDragging(false);
    },
    onDropAccepted: () => {
      setIsDragging(false);
    },
    noClick: false,
    noKeyboard: false,
    disabled: uploadStatus === 'uploading'
  });

  const removeFile = (e) => {
    e.stopPropagation();
    setPreview(null);
    setUploadStatus('idle');
    setError(null);
  };

  return (
    <div className="w-full">
      <div 
        {...getRootProps()} 
        className={`
          border-2 border-dashed rounded-xl p-8 text-center cursor-pointer transition-all duration-300
          ${isDragActive ? 'border-secondary bg-secondary/20' : 'border-gray-700 hover:border-gray-600'}
          ${preview ? 'p-4' : 'p-8'}
          ${uploadStatus === 'uploading' ? 'opacity-75 cursor-wait' : ''}
          relative
        `}
      >
        <input {...getInputProps()} />
        
        {uploadStatus === 'uploading' ? (
          <div className="flex flex-col items-center justify-center py-12">
            <div className="w-12 h-12 border-4 border-secondary border-t-transparent rounded-full animate-spin mb-4"></div>
            <p className="text-lg text-white font-medium">Analyzing...</p>
            <p className="text-gray-400">Please wait while we analyze your image</p>
          </div>
        ) : uploadStatus === 'success' ? (
          <div className="flex flex-col items-center justify-center py-6">
            <div className="w-16 h-16 bg-green-500/20 rounded-full flex items-center justify-center mb-4">
              <FaCheck className="text-green-400 text-2xl" />
            </div>
            <p className="text-lg text-white font-medium">Analysis complete!</p>
            <p className="text-gray-400">Result displayed below</p>
          </div>
        ) : preview ? (
          <div className="relative group">
            <div className="relative">
              <img 
                src={preview} 
                alt="Preview" 
                className="max-h-64 mx-auto rounded-lg object-contain"
              />
              <div className="absolute inset-0 bg-black/50 opacity-0 group-hover:opacity-100 transition-opacity flex items-center justify-center">
                <div className="bg-white/90 text-gray-800 px-4 py-2 rounded-full text-sm font-medium">
                  <FaUpload className="inline mr-2" />
                  Replace image
                </div>
              </div>
            </div>
            <button
              onClick={removeFile}
              className="absolute -top-2 -right-2 bg-red-500 text-white rounded-full p-1.5 opacity-0 group-hover:opacity-100 transition-opacity hover:bg-red-600"
              aria-label="Remove image"
              type="button"
            >
              <FaTimes className="w-4 h-4" />
            </button>
          </div>
        ) : (
          <div className="flex flex-col items-center">
            <div className={`w-20 h-20 rounded-full flex items-center justify-center mb-4 transition-colors ${
              isDragActive ? 'bg-secondary/20 text-secondary' : 'bg-gray-800 text-gray-400'
            }`}>
              {isDragActive ? (
                <FaUpload className="text-3xl animate-bounce" />
              ) : (
                <FaImage className="text-3xl" />
              )}
            </div>
            <h3 className="text-xl font-semibold text-white mb-2">
              {isDragActive ? 'Drop your image here' : 'Drag and drop your image'}
            </h3>
            <p className="text-gray-400 mb-4">
              or <span className="text-secondary font-medium">browse</span> your files
            </p>
            <div className="inline-flex items-center px-4 py-2 border border-gray-700 rounded-lg bg-gray-800 text-gray-300 text-sm hover:bg-gray-700 transition-colors">
              <FaUpload className="mr-2" />
              Select a file
            </div>
            <p className="text-xs text-gray-500 mt-4">
              Supported formats: JPG, PNG (max. 5MB)
            </p>
          </div>
        )}
      </div>
      
      {error && (
        <div className="mt-3 text-red-400 text-sm text-center animate-fade-in">
          {error}
        </div>
      )}
    </div>
  );
};

export default FileUploader;
