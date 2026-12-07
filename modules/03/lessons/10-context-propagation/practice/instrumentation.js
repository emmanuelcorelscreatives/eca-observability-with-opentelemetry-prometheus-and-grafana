const { NodeSDK } = require('@opentelemetry/sdk-node');
const {
  ConsoleSpanExporter,
  SimpleSpanProcessor,
} = require('@opentelemetry/sdk-trace');

const sdk = new NodeSDK({
  serviceName: process.argv[2] === 'front' ? 'checkout-api' : 'pricing-api',
  spanProcessors: [
    new SimpleSpanProcessor({ exporter: new ConsoleSpanExporter() }),
  ],
});
sdk.start();
