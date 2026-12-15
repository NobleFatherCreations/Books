import pl from '../../content/index/playlist.json';
// The "note" in playlist.json is a build-time hint that names an env placeholder; it must never ship.
const cdn = (import.meta.env.PUBLIC_MEDIA_CDN_URL || '').replace(/\/$/, '');
export const GET = () => new Response(JSON.stringify({ tracks: (pl as any).tracks.map((t: any) => ({ ...t, url: `${cdn}/audio/${t.file}` })) }), { headers: { 'content-type': 'application/json' } });
