const http = require('node:http');
const { context, propagation, trace } = require('@opentelemetry/api');

const tracer = trace.getTracer('journey');

if (process.argv[2] === 'pricing') {
  const jobs = [];

  // Registered before any request: this timer does not inherit a request's context.
  setInterval(() => {
    const job = jobs.shift();
    if (!job) return;

    const parent = propagation.extract(context.active(), job.meta);
    tracer.startActiveSpan('send-receipt', {}, parent, (span) => {
      try {
        console.log('completed queued job');
      } finally {
        span.end();
      }
    });
  }, 250);

  http.createServer((req, res) => {
    if (req.url !== '/price') {
      res.writeHead(404);
      res.end();
      return;
    }

    const incoming = propagation.extract(context.active(), req.headers);
    tracer.startActiveSpan('price', {}, incoming, (span) => {
      try {
        const meta = {};
        propagation.inject(context.active(), meta);
        jobs.push({ meta });
        res.end('priced');
      } finally {
        span.end();
      }
    });
  }).listen(8081, '127.0.0.1', () => console.log('pricing ready'));
} else if (process.argv[2] === 'front') {
  http.createServer((req, res) => {
    if (req.url !== '/checkout') {
      res.writeHead(404);
      res.end();
      return;
    }

    tracer.startActiveSpan('checkout', async (span) => {
      try {
        const headers = {};
        propagation.inject(context.active(), headers);
        const response = await fetch('http://127.0.0.1:8081/price', { headers });
        if (!response.ok) {
          res.writeHead(502);
          res.end('pricing failed');
          return;
        }
        await response.text();
        res.end('checkout accepted');
      } catch (error) {
        res.writeHead(502);
        res.end('pricing unavailable');
      } finally {
        span.end();
      }
    });
  }).listen(8080, '127.0.0.1', () => console.log('front ready'));
}
