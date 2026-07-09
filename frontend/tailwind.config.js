/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}", // <--- CRITICAL: Double check this line has the extra stars
  ],
  theme: {
    extend: {
      colors: {
        slate: {
          900: '#1F2937',
        },
        moss: {
          50: '#f4f7f5',
          100: '#e3eae5',
          600: '#4c6e58',
          800: '#2f4537',
        },
        earth: {
          beig: '#f7f5f0',
        },
        cyan: {
          500: '#06b6d4',
        }
      },
      fontFamily: {
        sans: ['Inter', 'SF Pro Display', '-apple-system', 'sans-serif'],
      },
    },
  },
  plugins: [],
}