import "./globals.css";
import { ReactNode } from "react";


export const metadata = {
  title: "Saṁvṛtti",
  description: "Autonomous Regulatory Intelligence for Indian Banking"
};


export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}

