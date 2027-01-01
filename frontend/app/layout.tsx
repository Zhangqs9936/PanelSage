import type { Metadata } from "next";
import AppShell from "@/components/AppShell";
import { withBase } from "@/lib/demo";
import "./globals.css";

export const metadata: Metadata = {
  title: "智面 PanelSage · 智能面试系统",
  description: "基于多智能体协作与 GraphRAG 的智能面试系统，提供项目追问、在线编程判题和逐题复盘。",
  icons: { icon: { url: withBase("/panelsage.svg"), type: "image/svg+xml" } },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html
      lang="zh-CN"
      className="h-full antialiased"
    >
      <body className="min-h-full flex flex-col">
        <AppShell>{children}</AppShell>
      </body>
    </html>
  );
}
