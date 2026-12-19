import { NextResponse } from "next/server";
import { scan } from "@/lib/scanner";

export async function POST(req: Request) {
  const { text } = await req.json();
  return NextResponse.json(scan(String(text ?? "").slice(0, 2000)));
}
