import type { Metadata } from "next";
import "./globals.css";
import { Sidebar } from "@/components/layout/sidebar";

export const metadata: Metadata = {
  title: "OrbitStack // Reliability Layer",
  description: "Extreme Environment Datacenter Observability and Fault Simulation Operating Layer",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className="antialiased font-sans">
        <div className="flex min-h-screen bg-zinc-50 text-zinc-950">
          <Sidebar />
          <main className="flex-1 overflow-y-auto h-screen relative no-scrollbar">
            {children}
          </main>
        </div>
      </body>
    </html>
  );
}
