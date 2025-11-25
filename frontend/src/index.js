/**
 * React Entry Point
 *
 * This is the main entry file for the React application.
 * It renders the App component into the HTML page.
 *
 * For beginners:
 * - This file connects React to the HTML
 * - ReactDOM.createRoot() is the new React 18 way to render
 * - It finds the element with id='root' in public/index.html
 * - Then renders our App component inside it
 */

import React from 'react';
import ReactDOM from 'react-dom/client';
import './index.css';
import App from './App';

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
