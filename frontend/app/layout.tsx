import "./globals.css";

export const metadata = {
  title: "Stock Analyzer",
  description: "AI-powered stock insights",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
