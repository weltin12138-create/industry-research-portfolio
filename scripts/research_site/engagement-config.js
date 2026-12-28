/* Deploy only a verified HTTPS API. Blank means unavailable; never substitute demo counts.
 * "client" uses a first-party random browser ID, while "cookie" retains V3 session cookies.
 * This file is public: no secrets, paid keys, credentials, or private visitors' data here. */
window.WELTIN_METRICS_API = "https://weltin-reading-metrics.weltin12138.workers.dev/api/v1";
window.WELTIN_METRICS_AUTH = "client";
