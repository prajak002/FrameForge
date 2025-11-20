'use client';

import { useState, useEffect } from 'react';

interface MarketingData {
  brand_analysis?: {
    overall_score?: number;
    scores?: Record<string, number>;
    strengths?: string[];
    improvements?: string[];
    best_use_cases?: string[];
  };
  marketing_copy?: {
    headline?: string;
    short_description?: string;
    instagram_caption?: string;
    cta?: string;
    seo_keywords?: string[];
    hashtags?: string[];
  };
  ab_suggestions?: {
    variations?: Array<{
      type?: string;
      suggestion?: string;
      expected_impact?: string;
    }>;
  };
  social_variants?: Record<string, string>;
  competitive_analysis?: {
    unique_selling_points?: string[];
    market_positioning?: string;
    confidence_score?: number;
  };
}

interface Product {
  id: string;
  name: string | null;
  keyFrameUrl: string;
  cropUrl: string;
  enhancedUrls: string[];
  marketingData?: MarketingData;
}

interface Job {
  jobId: string;
  status: 'PENDING' | 'PROCESSING' | 'DONE' | 'ERROR';
  products: Product[];
  videoUrl?: string;
  frameUrls?: string[];
  errorMessage?: string;
}

export default function Home() {
  const [url, setUrl] = useState('');
  const [jobId, setJobId] = useState<string | null>(null);
  const [job, setJob] = useState<Job | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [selectedProduct, setSelectedProduct] = useState<Product | null>(null);

  const submit = async () => {
    if (!url.trim()) {
      alert('Please enter a YouTube URL');
      return;
    }

    setIsSubmitting(true);
    try {
      const res = await fetch('/api/jobs', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ youtubeUrl: url }),
      });

      if (!res.ok) throw new Error('Failed to submit job');
      
      const data = await res.json();
      setJobId(data.jobId);
      setJob(data);
    } catch (error) {
      console.error(error);
      alert('Error submitting job');
    } finally {
      setIsSubmitting(false);
    }
  };

  useEffect(() => {
    if (!jobId) return;

    const interval = setInterval(async () => {
      try {
        const res = await fetch(`/api/jobs/${jobId}`);
        if (!res.ok) throw new Error('Failed to fetch job status');
        
        const data = await res.json();
        setJob(data);

        if (data.status === 'DONE' || data.status === 'ERROR') {
          clearInterval(interval);
        }
      } catch (error) {
        console.error(error);
      }
    }, 2000);

    return () => clearInterval(interval);
  }, [jobId]);

  return (
    <main className="min-h-screen bg-gradient-to-br from-gray-900 via-purple-900 to-gray-900 text-white">
      <div className="container mx-auto px-4 py-12 max-w-6xl">
        <h1 className="text-5xl font-bold text-center mb-4 bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-purple-400">
          AI Product Imagery from YouTube
        </h1>
        <p className="text-center text-gray-300 mb-12">
          Extract and enhance product images from YouTube videos using AI
        </p>

        <div className="bg-gray-800/50 backdrop-blur-sm rounded-2xl p-8 mb-8 shadow-2xl">
          <div className="flex gap-4">
            <input
              type="text"
              value={url}
              onChange={(e) => setUrl(e.target.value)}
              placeholder="Enter YouTube URL (e.g., https://www.youtube.com/watch?v=...)"
              className="flex-1 px-4 py-3 bg-gray-700/50 border border-gray-600 rounded-lg focus:outline-none focus:ring-2 focus:ring-purple-500 focus:border-transparent text-white placeholder-gray-400"
              disabled={isSubmitting || (job?.status === 'PROCESSING')}
            />
            <button
              onClick={submit}
              disabled={isSubmitting || (job?.status === 'PROCESSING')}
              className="px-8 py-3 bg-gradient-to-r from-blue-500 to-purple-600 hover:from-blue-600 hover:to-purple-700 disabled:from-gray-600 disabled:to-gray-700 rounded-lg font-semibold transition-all duration-200 shadow-lg hover:shadow-xl disabled:cursor-not-allowed"
            >
              {isSubmitting || (job?.status === 'PROCESSING') ? 'Processing...' : 'Process Video'}
            </button>
          </div>
        </div>

        {job && (
          <div className="space-y-6">
            <div className="bg-gray-800/50 backdrop-blur-sm rounded-xl p-6 shadow-xl">
              <h2 className="text-2xl font-bold mb-4">Job Status</h2>
              <div className="flex items-center gap-4">
                <span className="text-gray-300">Status:</span>
                <span className={`px-4 py-2 rounded-full font-semibold ${
                  job.status === 'DONE' ? 'bg-green-500/20 text-green-400' :
                  job.status === 'ERROR' ? 'bg-red-500/20 text-red-400' :
                  job.status === 'PROCESSING' ? 'bg-yellow-500/20 text-yellow-400 animate-pulse' :
                  'bg-gray-500/20 text-gray-400'
                }`}>
                  {job.status}
                </span>
              </div>
              {job.errorMessage && (
                <div className="mt-4 p-4 bg-red-500/10 border border-red-500/50 rounded-lg">
                  <p className="text-red-400 font-semibold">Error: {job.errorMessage}</p>
                </div>
              )}
            </div>

            {job.products && job.products.length > 0 && (
              <div>
                <h2 className="text-2xl font-bold mb-6">Detected Products ({job.products.length})</h2>
                <div className="grid gap-8">
                  {job.products.map((product) => (
                    <div key={product.id} className="bg-gray-800/50 backdrop-blur-sm rounded-xl p-6 shadow-xl">
                      <h3 className="text-xl font-bold mb-4 text-purple-400">
                        {product.name || 'Unnamed Product'}
                      </h3>
                      
                      <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4 mb-6">
                        {product.keyFrameUrl && (
                          <div>
                            <p className="text-sm text-gray-400 mb-2 font-semibold">📸 Key Frame</p>
                            <img
                              src={product.keyFrameUrl}
                              alt="Key frame"
                              className="w-full h-48 object-cover rounded-lg border-2 border-gray-700 hover:border-blue-500 transition-colors cursor-pointer"
                              onClick={() => window.open(product.keyFrameUrl, '_blank')}
                            />
                          </div>
                        )}
                        
                        {product.cropUrl && (
                          <div>
                            <p className="text-sm text-gray-400 mb-2 font-semibold">✂️ Cropped Product</p>
                            <img
                              src={product.cropUrl}
                              alt="Cropped product"
                              className="w-full h-48 object-contain bg-gray-900/50 rounded-lg border-2 border-gray-700 hover:border-green-500 transition-colors cursor-pointer"
                              onClick={() => window.open(product.cropUrl, '_blank')}
                            />
                          </div>
                        )}
                      </div>

                      {product.enhancedUrls && product.enhancedUrls.length > 0 && (
                        <div>
                          <p className="text-sm text-gray-400 mb-3 font-semibold">✨ AI Enhanced Versions ({product.enhancedUrls.length})</p>
                          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
                            {product.enhancedUrls.map((url, idx) => (
                              <div key={idx} className="relative group">
                                <img
                                  src={url}
                                  alt={`Enhanced ${idx + 1}`}
                                  className="w-full h-40 object-contain bg-gray-900/50 rounded-lg border-2 border-gray-700 group-hover:border-purple-500 transition-all group-hover:scale-105 cursor-pointer"
                                  onClick={() => window.open(url, '_blank')}
                                />
                                <span className="absolute bottom-2 right-2 bg-black/70 text-white text-xs px-2 py-1 rounded">
                                  #{idx + 1}
                                </span>
                              </div>
                            ))}
                          </div>
                        </div>
                      )}

                      {/* Marketing Insights Panel */}
                      {product.marketingData && (
                        <div className="mt-6 border-t-2 border-purple-500/30 pt-6">
                          <h4 className="text-lg font-bold mb-4 text-yellow-400 flex items-center gap-2">
                            🎯 Brand Marketing Insights
                          </h4>
                          
                          {/* Brand Consistency Score */}
                          {product.marketingData.brand_analysis && (
                            <div className="mb-6 bg-gradient-to-r from-purple-900/30 to-blue-900/30 rounded-lg p-4">
                              <h5 className="font-semibold text-blue-300 mb-3">📊 Marketing Score</h5>
                              <div className="flex items-center gap-4 mb-3">
                                <span className="text-4xl font-bold text-yellow-400">
                                  {product.marketingData.brand_analysis.overall_score?.toFixed(1) || 'N/A'}/10
                                </span>
                                <div className="flex-1">
                                  <div className="w-full bg-gray-700 rounded-full h-3">
                                    <div 
                                      className="bg-gradient-to-r from-yellow-400 to-green-400 h-3 rounded-full transition-all"
                                      style={{ width: `${(product.marketingData.brand_analysis.overall_score || 0) * 10}%` }}
                                    />
                                  </div>
                                </div>
                              </div>
                              
                              {product.marketingData.brand_analysis.strengths && product.marketingData.brand_analysis.strengths.length > 0 && (
                                <div className="mb-3">
                                  <p className="text-sm font-semibold text-green-400 mb-1">✅ Strengths:</p>
                                  <ul className="text-sm text-gray-300 space-y-1">
                                    {product.marketingData.brand_analysis.strengths.map((s, i) => (
                                      <li key={i}>• {s}</li>
                                    ))}
                                  </ul>
                                </div>
                              )}
                              
                              {product.marketingData.brand_analysis.improvements && product.marketingData.brand_analysis.improvements.length > 0 && (
                                <div>
                                  <p className="text-sm font-semibold text-orange-400 mb-1">💡 Improvements:</p>
                                  <ul className="text-sm text-gray-300 space-y-1">
                                    {product.marketingData.brand_analysis.improvements.map((s, i) => (
                                      <li key={i}>• {s}</li>
                                    ))}
                                  </ul>
                                </div>
                              )}
                            </div>
                          )}

                          {/* Marketing Copy */}
                          {product.marketingData.marketing_copy && (
                            <div className="mb-6 bg-gradient-to-r from-green-900/30 to-teal-900/30 rounded-lg p-4">
                              <h5 className="font-semibold text-green-300 mb-3">✍️ AI-Generated Marketing Copy</h5>
                              
                              {product.marketingData.marketing_copy.headline && (
                                <div className="mb-3">
                                  <p className="text-xs text-gray-400">Headline:</p>
                                  <p className="text-lg font-bold text-white">{product.marketingData.marketing_copy.headline}</p>
                                </div>
                              )}
                              
                              {product.marketingData.marketing_copy.short_description && (
                                <div className="mb-3">
                                  <p className="text-xs text-gray-400">Description:</p>
                                  <p className="text-sm text-gray-200">{product.marketingData.marketing_copy.short_description}</p>
                                </div>
                              )}
                              
                              {product.marketingData.marketing_copy.cta && (
                                <div className="mb-3">
                                  <button className="px-4 py-2 bg-green-600 hover:bg-green-700 rounded-lg font-semibold text-white text-sm">
                                    {product.marketingData.marketing_copy.cta}
                                  </button>
                                </div>
                              )}
                              
                              {product.marketingData.marketing_copy.hashtags && product.marketingData.marketing_copy.hashtags.length > 0 && (
                                <div>
                                  <p className="text-xs text-gray-400 mb-1">Hashtags:</p>
                                  <div className="flex flex-wrap gap-2">
                                    {product.marketingData.marketing_copy.hashtags.map((tag, i) => (
                                      <span key={i} className="text-xs bg-teal-800/50 px-2 py-1 rounded">
                                        {tag}
                                      </span>
                                    ))}
                                  </div>
                                </div>
                              )}
                            </div>
                          )}

                          {/* A/B Testing Suggestions */}
                          {product.marketingData.ab_suggestions?.variations && product.marketingData.ab_suggestions.variations.length > 0 && (
                            <div className="mb-6 bg-gradient-to-r from-orange-900/30 to-red-900/30 rounded-lg p-4">
                              <h5 className="font-semibold text-orange-300 mb-3">🔬 A/B Test Suggestions</h5>
                              <div className="space-y-3">
                                {product.marketingData.ab_suggestions.variations.map((v, i) => (
                                  <div key={i} className="bg-black/30 rounded p-3">
                                    <p className="text-sm font-semibold text-orange-200">{v.type}</p>
                                    <p className="text-xs text-gray-300 mt-1">{v.suggestion}</p>
                                    <p className="text-xs text-gray-400 mt-1 italic">Expected: {v.expected_impact}</p>
                                  </div>
                                ))}
                              </div>
                            </div>
                          )}

                          {/* Social Media Optimization */}
                          {product.marketingData.social_variants && Object.keys(product.marketingData.social_variants).length > 0 && (
                            <div className="mb-6 bg-gradient-to-r from-pink-900/30 to-purple-900/30 rounded-lg p-4">
                              <h5 className="font-semibold text-pink-300 mb-3">📱 Social Media Recommendations</h5>
                              <div className="grid md:grid-cols-2 gap-3">
                                {Object.entries(product.marketingData.social_variants).map(([platform, rec]) => (
                                  <div key={platform} className="bg-black/30 rounded p-3">
                                    <p className="text-sm font-semibold text-pink-200 capitalize">{platform}</p>
                                    <p className="text-xs text-gray-300 mt-1">{rec}</p>
                                  </div>
                                ))}
                              </div>
                            </div>
                          )}

                          {/* Competitive Analysis */}
                          {product.marketingData.competitive_analysis && (
                            <div className="bg-gradient-to-r from-indigo-900/30 to-blue-900/30 rounded-lg p-4">
                              <h5 className="font-semibold text-indigo-300 mb-3">⚔️ Competitive Positioning</h5>
                              
                              {product.marketingData.competitive_analysis.market_positioning && (
                                <div className="mb-3">
                                  <span className="inline-block px-3 py-1 bg-indigo-600 rounded-full text-sm font-semibold">
                                    {product.marketingData.competitive_analysis.market_positioning} Market
                                  </span>
                                </div>
                              )}
                              
                              {product.marketingData.competitive_analysis.unique_selling_points && (
                                <div>
                                  <p className="text-xs text-gray-400 mb-1">Unique Selling Points:</p>
                                  <ul className="text-sm text-gray-300 space-y-1">
                                    {product.marketingData.competitive_analysis.unique_selling_points.map((usp, i) => (
                                      <li key={i}>🎯 {usp}</li>
                                    ))}
                                  </ul>
                                </div>
                              )}
                            </div>
                          )}
                        </div>
                      )}
                    </div>
                  ))}
                </div>
              </div>
            )}

            {job.videoUrl && (
              <div className="bg-gray-800/50 backdrop-blur-sm rounded-xl p-6 shadow-xl">
                <h2 className="text-2xl font-bold mb-4">🎬 Source Video</h2>
                <video 
                  controls 
                  className="w-full max-w-3xl mx-auto rounded-lg border-2 border-gray-700"
                  src={job.videoUrl}
                >
                  Your browser does not support the video tag.
                </video>
              </div>
            )}

            {job.frameUrls && job.frameUrls.length > 0 && (
              <div className="bg-gray-800/50 backdrop-blur-sm rounded-xl p-6 shadow-xl">
                <h2 className="text-2xl font-bold mb-4">🎞️ Extracted Frames ({job.frameUrls.length})</h2>
                <div className="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-6 gap-4">
                  {job.frameUrls.map((frameUrl, idx) => (
                    <div key={idx} className="relative group">
                      <img
                        src={frameUrl}
                        alt={`Frame ${idx + 1}`}
                        className="w-full h-32 object-cover rounded-lg border-2 border-gray-700 group-hover:border-blue-400 transition-all group-hover:scale-110 cursor-pointer"
                        onClick={() => window.open(frameUrl, '_blank')}
                      />
                      <span className="absolute top-2 left-2 bg-black/80 text-white text-xs px-2 py-1 rounded">
                        Frame {idx + 1}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        )}
      </div>
    </main>
  );
}

