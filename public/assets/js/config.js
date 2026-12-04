// Local development -> Flask on http://127.0.0.1:5000
// Deployed (Vercel) -> the API lives on the same site under /api
window.XYZ_API_URL = ["localhost", "127.0.0.1"].includes(location.hostname)
  ? "http://127.0.0.1:5000/api"
  : "/api";
