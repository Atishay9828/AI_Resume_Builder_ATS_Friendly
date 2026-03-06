import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import path from 'path'
import { fileURLToPath } from 'url'
import fs from 'fs'

const __dirname = path.dirname(fileURLToPath(import.meta.url))

// Custom plugin to serve the outputs directory from the parent folder mapping to /outputs
function serveOutputsPlugin() {
  return {
    name: 'serve-outputs',
    configureServer(server) {
      server.middlewares.use('/outputs', (req, res, next) => {
        // Determine the requested file path relative to the parent directory
        const filePath = path.resolve(__dirname, '..', 'outputs', req.url.slice(1).split('?')[0]);
        if (fs.existsSync(filePath) && fs.statSync(filePath).isFile()) {
          const stat = fs.statSync(filePath);
          res.writeHead(200, {
            'Content-Type': req.url.endsWith('.pdf') ? 'application/pdf' : 'text/plain',
            'Content-Length': stat.size,
            'Access-Control-Allow-Origin': '*'
          });
          fs.createReadStream(filePath).pipe(res);
        } else {
          next();
        }
      });
    }
  }
}

// https://vite.dev/config/
export default defineConfig({
  plugins: [react(), serveOutputsPlugin()],
  server: {
    proxy: {
      '/generate-resume': {
        target: 'http://localhost:8000',
        changeOrigin: true
      }
    }
  },
  resolve: {
    alias: {
      "@": path.resolve(__dirname, "./src"),
    },
  },
})
