export const metadata = {
  title: 'Login App',
  description: 'Login with FastAPI and SQLite',
};

import './globals.css';

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        <main>{children}</main>
      </body>
    </html>
  );
}
