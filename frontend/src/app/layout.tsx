import type { Metadata } from "next";
import "./globals.css";
export const metadata: Metadata = { title: "Dev's portfolio chatbot", description: "Explore Dev Sharma's professional profile." };
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) { return <html lang="en"><body>{children}</body></html>; }
