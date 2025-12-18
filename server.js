const http = require('http');
const fs = require('fs');
const path = require('path');
const { exec } = require('child_process');

const PORT = 3000;
const HOST = 'localhost';

const server = http.createServer((req, res) => {
  // API: Run Spark Job
  if (req.url === '/api/run-spark' && req.method === 'POST') {
    console.log('⚡ Received request to run Spark Job...');
    const command = `spark-submit spark_processor.py sample_dataset.csv`;

    exec(command, (error, stdout, stderr) => {
      res.writeHead(200, { 'Content-Type': 'application/json' });
      if (error) {
        console.error(`❌ Spark execution error: ${error.message}`);
        res.end(JSON.stringify({
          success: false,
          message: "Failed to run Spark job. Is 'spark-submit' installed?",
          details: error.message
        }));
        return;
      }
      console.log(`✅ Spark Job Completed!`);
      console.log(stdout);
      res.end(JSON.stringify({
        success: true,
        message: "Spark Analysis Completed!",
        output: stdout
      }));
    });
    return;
  }

  // Default to index.html
  let filePath = req.url === '/' ? '/index.html' : req.url;
  filePath = path.join(__dirname, filePath);

  // Security: prevent directory traversal
  const realPath = path.resolve(filePath);
  if (!realPath.startsWith(path.resolve(__dirname))) {
    res.writeHead(403); res.end('Forbidden'); return;
  }

  fs.readFile(filePath, (err, data) => {
    if (err) {
      res.writeHead(404); res.end('File Not Found'); return;
    }

    let contentType = 'text/plain';
    if (filePath.endsWith('.html')) contentType = 'text/html';
    else if (filePath.endsWith('.css')) contentType = 'text/css';
    else if (filePath.endsWith('.js')) contentType = 'application/javascript';
    else if (filePath.endsWith('.json')) contentType = 'application/json';
    else if (filePath.endsWith('.png')) contentType = 'image/png';
    else if (filePath.endsWith('.jpg') || filePath.endsWith('.jpeg')) contentType = 'image/jpeg';


    res.writeHead(200, { 'Content-Type': contentType });
    res.end(data);
  });
});

server.on('error', (e) => {
  if (e.code === 'EADDRINUSE') {
    console.error(`Port ${PORT} is busy. run.bat handles this.`);
    process.exit(1);
  } else {
    console.error(e);
  }
});

server.listen(PORT, HOST, () => {
  console.log(`🚀 Social Media Trend Analyzer running at http://${HOST}:${PORT}`);
  console.log(`🔗 Linked to Spark UI at http://DESKTOP-ODE3D7K:4040`);
});

// Auto-open Browser
setTimeout(() => {
  const url = `http://localhost:${PORT}`;
  const start = (process.platform == 'darwin' ? 'open' : process.platform == 'win32' ? 'start' : 'xdg-open');
  exec(`${start} ${url}`);
}, 1000);
