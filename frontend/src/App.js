/**
 * ============================================================
 * Property Loan RAG System - React Frontend
 * ============================================================
 *
 * This is the main React component for the web interface.
 * It provides a user-friendly UI for querying the AI system.
 *
 * For beginners:
 * - React is a JavaScript library for building user interfaces
 * - Components are reusable pieces of UI (like LEGO blocks)
 * - useState is a "hook" for managing component state
 * - axios is used for making HTTP requests to the backend API
 */

import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';

// API base URL - change this if your backend runs on a different port
const API_BASE_URL = 'http://localhost:8000';

function App() {
  /**
   * STATE MANAGEMENT
   *
   * For beginners:
   * - useState creates a piece of state (data that can change)
   * - Format: const [value, setValue] = useState(initialValue)
   * - When state changes, React re-renders the component
   */

  // Query input and results
  const [query, setQuery] = useState('');
  const [answer, setAnswer] = useState('');
  const [properties, setProperties] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  // User management
  const [users, setUsers] = useState([]);
  const [selectedUserId, setSelectedUserId] = useState(null);
  const [userProfile, setUserProfile] = useState(null);
  const [isPersonalized, setIsPersonalized] = useState(false);

  // UI state
  const [activeTab, setActiveTab] = useState('query'); // 'query' or 'properties'

  /**
   * LOAD USERS ON COMPONENT MOUNT
   *
   * For beginners:
   * - useEffect runs code after the component renders
   * - [] as second argument means "run once when component mounts"
   * - This loads the list of users when the page first loads
   */
  useEffect(() => {
    loadUsers();
  }, []);

  /**
   * API FUNCTIONS
   * These functions make HTTP requests to the FastAPI backend
   */

  // Load list of users from the API
  const loadUsers = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/users`);
      setUsers(response.data.users);
    } catch (err) {
      console.error('Error loading users:', err);
    }
  };

  // Load a specific user's profile
  const loadUserProfile = async (userId) => {
    try {
      const response = await axios.get(`${API_BASE_URL}/users/${userId}`);
      setUserProfile(response.data);
      setSelectedUserId(userId);
    } catch (err) {
      console.error('Error loading user profile:', err);
      setError('Failed to load user profile');
    }
  };

  // Submit a query to the AI
  const handleQuerySubmit = async (e) => {
    e.preventDefault(); // Prevent form from refreshing the page

    if (!query.trim()) {
      setError('Please enter a query');
      return;
    }

    setLoading(true);
    setError('');
    setAnswer('');
    setProperties([]);

    try {
      let response;

      if (isPersonalized && selectedUserId) {
        // Personalized query with user context
        response = await axios.post(`${API_BASE_URL}/query/personalized`, {
          user_id: selectedUserId,
          query: query
        });
      } else {
        // Simple query without personalization
        response = await axios.post(`${API_BASE_URL}/query`, {
          query: query
        });
      }

      // Update state with the response
      setAnswer(response.data.answer);
      setProperties(response.data.properties || []);

    } catch (err) {
      console.error('Error submitting query:', err);
      setError(err.response?.data?.detail || 'Failed to process query. Make sure the backend is running.');
    } finally {
      setLoading(false);
    }
  };

  /**
   * RENDER UI
   *
   * For beginners:
   * - JSX looks like HTML but it's actually JavaScript
   * - {variable} inserts JavaScript values into the HTML
   * - className is used instead of class (because class is a JavaScript keyword)
   * - onClick, onChange are event handlers
   */

  return (
    <div className="App">
      {/* Header */}
      <header className="header">
        <h1>🏠 Property Loan RAG System</h1>
        <p>AI-Powered Property Recommendations</p>
      </header>

      {/* Main Content */}
      <div className="container">
        {/* Tab Navigation */}
        <div className="tabs">
          <button
            className={activeTab === 'query' ? 'tab active' : 'tab'}
            onClick={() => setActiveTab('query')}
          >
            🔍 Ask AI
          </button>
          <button
            className={activeTab === 'properties' ? 'tab active' : 'tab'}
            onClick={() => setActiveTab('properties')}
          >
            🏘️ Browse Properties
          </button>
        </div>

        {/* Query Tab */}
        {activeTab === 'query' && (
          <div className="query-section">
            {/* User Selection */}
            <div className="user-selection">
              <label>
                <input
                  type="checkbox"
                  checked={isPersonalized}
                  onChange={(e) => setIsPersonalized(e.target.checked)}
                />
                Enable Personalized Recommendations
              </label>

              {isPersonalized && (
                <div className="user-dropdown">
                  <label htmlFor="user-select">Select User:</label>
                  <select
                    id="user-select"
                    value={selectedUserId || ''}
                    onChange={(e) => loadUserProfile(Number(e.target.value))}
                  >
                    <option value="">Choose a user...</option>
                    {users.map(user => (
                      <option key={user.user_id} value={user.user_id}>
                        {user.full_name || user.email} (ID: {user.user_id})
                      </option>
                    ))}
                  </select>
                </div>
              )}

              {/* User Profile Display */}
              {userProfile && (
                <div className="user-profile-card">
                  <h3>👤 User Profile</h3>
                  <p><strong>Name:</strong> {userProfile.full_name || 'N/A'}</p>
                  <p><strong>Family Size:</strong> {userProfile.family_size || 'N/A'} people</p>
                  <p><strong>Budget:</strong> ${userProfile.min_budget?.toLocaleString() || '0'} - ${userProfile.max_budget?.toLocaleString() || '0'}</p>
                  <p><strong>Bedrooms:</strong> {userProfile.preferred_bedrooms_min || 'any'} - {userProfile.preferred_bedrooms_max || 'any'}</p>
                  {userProfile.preferred_cities && userProfile.preferred_cities.length > 0 && (
                    <p><strong>Preferred Cities:</strong> {userProfile.preferred_cities.join(', ')}</p>
                  )}
                </div>
              )}
            </div>

            {/* Query Form */}
            <form onSubmit={handleQuerySubmit} className="query-form">
              <div className="input-group">
                <textarea
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  placeholder={
                    isPersonalized && selectedUserId
                      ? "Ask me anything about properties for this user... (e.g., 'Show me properties that fit my family')"
                      : "Ask me about properties... (e.g., 'Show me homes under $1M with good schools')"
                  }
                  rows="4"
                  disabled={loading}
                />
              </div>

              <button type="submit" disabled={loading} className="submit-btn">
                {loading ? '🤔 Thinking...' : '🚀 Ask AI'}
              </button>
            </form>

            {/* Example Queries */}
            <div className="example-queries">
              <h3>💡 Try these example queries:</h3>
              <div className="examples">
                <button onClick={() => setQuery("Show me properties under $1 million")}>
                  Budget Search
                </button>
                <button onClick={() => setQuery("I need a home with a pool and big yard")}>
                  Feature Search
                </button>
                <button onClick={() => setQuery("What's available in San Jose?")}>
                  Location Search
                </button>
                {isPersonalized && selectedUserId && (
                  <button onClick={() => setQuery("Show me properties that fit my family")}>
                    Personalized Match
                  </button>
                )}
              </div>
            </div>

            {/* Error Display */}
            {error && (
              <div className="error-message">
                ⚠️ {error}
              </div>
            )}

            {/* Answer Display */}
            {answer && (
              <div className="answer-section">
                <h2>🤖 AI Response:</h2>
                <div className="answer-content">
                  {answer}
                </div>

                {/* Properties List */}
                {properties.length > 0 && (
                  <div className="properties-list">
                    <h3>📋 Relevant Properties:</h3>
                    {properties.map((property, index) => (
                      <div key={index} className="property-card">
                        <h4>Property {property.property_id}</h4>
                        <p><strong>City:</strong> {property.city}</p>
                        <p><strong>Bedrooms:</strong> {property.bedrooms}</p>
                        <p><strong>Price:</strong> ${property.price?.toLocaleString() || 'N/A'}</p>
                        {property.has_pool && <span className="badge">🏊 Pool</span>}
                        {property.has_yard && <span className="badge">🌳 Yard</span>}
                      </div>
                    ))}
                  </div>
                )}
              </div>
            )}
          </div>
        )}

        {/* Properties Tab */}
        {activeTab === 'properties' && (
          <div className="properties-section">
            <h2>🏘️ Browse All Properties</h2>
            <p>Coming soon: Browse and filter all available properties</p>
          </div>
        )}
      </div>

      {/* Footer */}
      <footer className="footer">
        <p>Powered by OpenAI GPT | Built with React & FastAPI</p>
      </footer>
    </div>
  );
}

export default App;
