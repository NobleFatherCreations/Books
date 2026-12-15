import pl from '../../content/index/playlist.json';
export const GET = () => new Response(JSON.stringify(pl), { headers: { 'content-type': 'application/json' } });
