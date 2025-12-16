// Test setup for Retro Gaming Platform
// This file configures the testing environment for property-based and unit tests

// Mock DOM APIs that might not be available in test environment
global.requestAnimationFrame = (callback) => {
  return setTimeout(callback, 16); // ~60fps
};

global.cancelAnimationFrame = (id) => {
  clearTimeout(id);
};

// Mock canvas context for testing
HTMLCanvasElement.prototype.getContext = jest.fn(() => ({
  fillRect: jest.fn(),
  clearRect: jest.fn(),
  fillStyle: '',
  strokeStyle: '',
  lineWidth: 1,
  beginPath: jest.fn(),
  moveTo: jest.fn(),
  lineTo: jest.fn(),
  stroke: jest.fn(),
  fill: jest.fn(),
  arc: jest.fn(),
  rect: jest.fn(),
  save: jest.fn(),
  restore: jest.fn(),
  translate: jest.fn(),
  scale: jest.fn(),
  rotate: jest.fn(),
  drawImage: jest.fn(),
  createImageData: jest.fn(),
  getImageData: jest.fn(),
  putImageData: jest.fn(),
  measureText: jest.fn(() => ({ width: 0 })),
  font: '',
  textAlign: 'start',
  textBaseline: 'alphabetic'
}));

// Mock window.open for navigation testing
global.open = jest.fn();

// Setup console warnings for test debugging
const originalWarn = console.warn;
console.warn = (...args) => {
  if (args[0] && args[0].includes('Warning:')) {
    return; // Suppress React warnings in tests
  }
  originalWarn.apply(console, args);
};

// Global test utilities
global.createMockKeyboardEvent = (key, type = 'keydown') => {
  return new KeyboardEvent(type, {
    key: key,
    code: `Key${key.toUpperCase()}`,
    keyCode: key.charCodeAt(0),
    which: key.charCodeAt(0),
    bubbles: true,
    cancelable: true
  });
};

global.createMockCanvas = (width = 400, height = 400) => {
  const canvas = document.createElement('canvas');
  canvas.width = width;
  canvas.height = height;
  return canvas;
};

// Fast-check configuration for consistent property testing
global.FC_CONFIG = {
  numRuns: 100, // Minimum iterations as specified in design
  verbose: false,
  seed: 42 // Fixed seed for reproducible tests
};