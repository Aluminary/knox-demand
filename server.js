// Knox Demand — Railway Static Site Server
// This file lets Railway auto-detect and serve static files

const express = require('express');
const path = require('path');

const app = express();
const PORT = process.env.PORT || 3000;

// Serve static files from public directory
app.use(express.static(path.join(__dirname, 'public')));

// Handle SPA routing (if you add future React/Vue content)
app.get('*', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

// Graceful shutdown for Railway cold starts
const server = app.listen(PORT, () => {
    console.log(`Knox Demand listening on port ${PORT}`);
});

process.on('SIGTERM', () => {
    console.log('SIGTERM received. Shutting down gracefully...');
    server.close(() => process.exit(0));
});

process.on('SIGINT', () => {
    console.log('SIGINT received. Shutting down gracefully...');
    server.close(() => process.exit(0));
});

// Error handler for production (no stack traces)
app.use((err, req, res, next) => {
    console.error(err.stack);
    res.status(500).send('Something happened!');
});
