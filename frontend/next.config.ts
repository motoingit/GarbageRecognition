import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // @ts-ignore: Permitting local network cross-origin access from phones/devices
  allowedDevOrigins: [
    '192.168.*.*',       // covers entire local subnet
    'localhost',
    '127.0.0.1',
  ],
};

export default nextConfig;