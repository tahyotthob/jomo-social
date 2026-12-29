// Render an animated HTML page to video by stepping its CSS animations frame by frame.
// Usage: node render_video.js <page.html> <out.mp4|out.mov> [seconds] [fps]
// .mp4 gives an opaque H.264 file; .mov gives a transparent overlay (QuickTime Animation) for compositing.
const { chromium } = require('playwright'); const { spawn } = require('child_process'); const path = require('path');
(async () => {
  const [file, out, secArg, fpsArg] = process.argv.slice(2); const fps = +(fpsArg || 30); const alpha = out.endsWith('.mov');
  const b = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(file)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  const dur = +(secArg || await p.evaluate(() => document.body.dataset.duration));
  const enc = alpha ? ['-c:v', 'qtrle', '-pix_fmt', 'argb']
    : ['-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', '-movflags', '+faststart'];
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', alpha ? 'png' : 'mjpeg', '-i', '-',
    ...enc, out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const n = Math.round(dur * fps);
  for (let i = 0; i < n; i++) {
    await p.evaluate(t => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; }), i * 1000 / fps);
    const buf = await p.screenshot(alpha ? { type: 'png', omitBackground: true } : { type: 'jpeg', quality: 95 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log('done', n, 'frames');
})();
