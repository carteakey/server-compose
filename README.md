# <img src="_assets/docker-compose.png" height="30" align="center"/> server-compose

A collection of sample [docker compose](https://docs.docker.com/compose/) files and configurations of popular [self hosted](https://www.reddit.com/r/selfhosted/) for quick reference! Sensible configurations, ports, and folder structures used wherever possible.

**Browse the catalog:** [carteakey.github.io/server-compose](https://carteakey.github.io/server-compose/) — searchable, filterable service index (generated from this README).

## Stack Architecture

![Architecture Overview](docs/diagrams/architecture-overview.svg)

# How to Use

- Install [Docker](https://docs.docker.com/get-docker/).
- Download / Clone the github repo.
```bash
cd /opt/
git clone https://github.com/carteakey/server-compose.git
```
- Open the folders of the respective application(s) you want to install.
```bash
cd <<your application>>
```
- Replace &lt;parameters&gt; with your values. More details on each application's link and README.md of each folder.
- Spin up the docker image.
```bash
docker compose up -d
```

- To stop and remove all containers of the application run:
```
docker compose down
```

Alternatively, use the excellent [Dockge](#dockge) to manage your stacks.

# Applications

:information_source: _Check out [awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) for an exhaustive list._

| Category           | Name                                         | Description | GitHub Repo | Docker Compose Link |
|--------------------|----------------------------------------------|-------------|-------------|---------------------|
| **Dashboard**      | [Homepage](https://gethomepage.dev) | A highly customizable homepage (or startpage / application dashboard) with Docker and service API integrations. Sample configurations are present for most of the listed apps. | [GitHub](https://github.com/gethomepage/homepage) | [Compose](homepage) |
|                    | [Homarr](https://homarr.dev/)                | Sleek server dashboard with Docker integration and service widgets. | [GitHub](https://github.com/homarr-labs/homarr) | [Compose](homarr) |
| **Home Automation**| [Home Assistant](https://www.home-assistant.io) | Open source home automation that puts local control and privacy first. | [GitHub](https://github.com/home-assistant/core) | [Compose](home-assistant) |
| **Networking**     | [Traefik](https://traefik.io/traefik/)       | Cloud-native reverse proxy with automatic HTTPS and Docker integration. | [GitHub](https://github.com/traefik/traefik) | [Compose](traefik) |
|                    | [AdGuard Home](https://adguard.com/adguard-home.html) | Network-wide DNS ad blocker and privacy protection. | [GitHub](https://github.com/AdguardTeam/AdGuardHome) | [Compose](adguard-home) |
|                    | [Pi-hole](https://pi-hole.net/)              | Network-wide DNS ad blocker (alternative to AdGuard Home). | [GitHub](https://github.com/pi-hole/pi-hole) | [Compose](pihole) |
|                    | [Cloudflare Tunnel](https://www.cloudflare.com/products/tunnel/) | Expose local services securely to the Cloudflare network without opening router ports. | [GitHub](https://github.com/cloudflare/cloudflared) | [Compose](cloudflare-tunnel) |
| **Identity / SSO** | [Authentik](https://goauthentik.io/)         | Identity provider with SSO, LDAP, SAML, and OIDC support. | [GitHub](https://github.com/goauthentik/authentik) | [Compose](authentik) |
| **Media Streaming**| [Plex Media Server](https://www.plex.tv/)    | Centralized home media playback system with a powerful central server. | | [Compose](plexmediaserver) |
|                    | [Jellyfin](https://jellyfin.org)             | Jellyfin is an alternative to the proprietary Emby and Plex, to provide media from a server to end-user devices via multiple apps. | [GitHub](https://github.com/jellyfin/jellyfin) | [Compose](jellyfin) |
|                    | [Navidrome Music Server](https://www.navidrome.org) | Modern Music Server and Streamer, compatible with Subsonic/Airsonic. | [GitHub](https://github.com/navidrome/navidrome) | [Compose](navidrome) |
|                    | [TubeArchivist](https://www.tubearchivist.com/) | Your self hosted YouTube media server. | [GitHub](https://github.com/tubearchivist/tubearchivist) | [Compose](tubearchivist) |
|                    | [Audiobookshelf](https://www.audiobookshelf.org/) | Self-hosted audiobook and podcast server. | [GitHub](https://github.com/advplyr/audiobookshelf) | [Compose](audiobookshelf) |
|                    | [Stash](https://stashapp.github.io/)        | An organizer and tagger for local media collections. | [GitHub](https://github.com/stashapp/stash) | [Compose](stash) |
|                    | Combined Media Server                       | Combined media server compose file containing Jellyfin, Sonarr, Radarr, Lidarr, Prowlarr, qBittorrent, Bazarr, Seerr, Readarr, FlareSolverr, and Pinchflat. | | [Compose](media-server) |
| **Media Downloaders** | [Transmission-OpenVPN](https://haugene.github.io/docker-transmission-openvpn/) | Run Transmission (Torrent Downloader) only when OpenVPN has an active tunnel. All _arr_ applications will use it to download media. | [GitHub](https://github.com/haugene/docker-transmission-openvpn) | [Compose](transmission-openvpn) |
|                    | [Radarr](https://radarr.video/)              | Radarr is an independent fork of Sonarr reworked for automatically downloading movies via Usenet and BitTorrent, à la Couchpotato. | [GitHub](https://github.com/Radarr/Radarr) | [Compose](radarr) |
|                    | [Sonarr](https://sonarr.tv/)                 | Automatic TV Shows downloader and manager for Usenet and BitTorrent. | [GitHub](https://github.com/Sonarr/Sonarr) | [Compose](sonarr) |
|                    | [Lidarr-on-steroids](https://github.com/youegraillot/lidarr-on-steroids) | A modded version of Lidarr with Native Deemix integration as an indexer and downloader for Lidarr. | [GitHub](https://github.com/youegraillot/lidarr-on-steroids) | [Compose](lidarr-on-steroids) |
|                    | [Prowlarr](https://wiki.servarr.com/prowlarr) | Indexer manager/proxy built on the popular _arr_ stack to integrate with your PVR apps. | [GitHub](https://github.com/Prowlarr/Prowlarr) | [Compose](prowlarr) |
|                    | [Bazarr](https://www.bazarr.media/)          | Companion application to Sonarr and Radarr that manages and downloads subtitles. | [GitHub](https://github.com/morpheus65535/bazarr) | [Compose](bazarr) |
|                    | [Deemix](https://deemix.app/)                | Barebone deezer downloader library. | | [Compose](deemix) |
| **File Sharing & Backup**| [Immich](https://immich.app/) | High performance self-hosted photo and video backup solution. | [GitHub](https://github.com/immich-app/immich) | [Compose](immich) |
|                    | [Nextcloud](https://nextcloud.com/install/#instructions-server) | A safe home for all your data. Access & share your files, calendars, contacts, mail & more from any device, on your terms. | [GitHub](https://github.com/nextcloud/server) | [Compose](nextcloud) |
|                    | [Paperless-ngx](https://docs.paperless-ngx.com) | Paperless-ngx is a document management system that transforms your physical documents into a searchable online archive so you can keep, well, less paper. | [GitHub](https://github.com/paperless-ngx/paperless-ngx) | [Compose](paperless-ngx) |
|                    | [PhotoPrism](https://photoprism.app/)       | AI-powered photo management and backup app with face/scene recognition. | [GitHub](https://github.com/photoprism/photoprism) | [Compose](photoprism) |
| **Password Management** | [Vaultwarden](https://github.com/dani-garcia/vaultwarden) | Lightweight Bitwarden-compatible password manager server. | [GitHub](https://github.com/dani-garcia/vaultwarden) | [Compose](vaultwarden) |
| **Container Management**|[Portainer](https://www.portainer.io)        | Lightweight management UI for Docker containers. | [GitHub](https://github.com/portainer/portainer) | [Compose](portainer) |
|                    | [Watchtower](https://watchtower.nickfedor.com/) | Automates Docker container base image updates (maintained fork; the original containrrr project was archived in Dec 2025). | [GitHub](https://github.com/nicholas-fedor/watchtower) | [Compose](watchtower) |
|                    | <a id="dockge"></a>[Dockge](https://dockge.kuma.pet) | A fancy, easy-to-use and reactive self-hosted docker compose.yaml stack-oriented manager. | [GitHub](https://github.com/louislam/dockge) | [Compose](dockge) |
| **Tools**          | [Epic Games Store Weekly Free Games](https://hub.docker.com/r/charlocharlie/epicgames-freegames) | Automatically redeem promotional free games from the Epic Games Store. | [GitHub](https://github.com/claabs/epicgames-freegames-node) | [Compose](epicgames-freegames) |
|                    | [pyLoad](https://pyload.net)                 | Free & Open Source lightweight download manager written in Python. | [GitHub](https://github.com/pyload/pyload) | [Compose](pyload) |
|                    | [changedetection.io](https://github.com/dgtlmoon/changedetection.io) | Web Site Change Detection and notifications. | [GitHub](https://github.com/dgtlmoon/changedetection.io) | [Compose](changedetection.io) |
|                    | [FileFlows](https://fileflows.com/)          | Fileflows lets you process files through a simple rule flow. | [GitHub](https://github.com/revenz/FileFlows) | [Compose](fileflows) |
|                    | [Stirling PDF](https://stirlingpdf.io/)      | Self-hosted PDF manipulation tool (merge, split, convert, OCR). | [GitHub](https://github.com/Stirling-Tools/Stirling-PDF) | [Compose](stirling-pdf) |
|                    | [IT Tools](https://it-tools.tech/)           | Collection of handy developer utilities (hash generators, encoders, etc). | [GitHub](https://github.com/CorentinTh/it-tools) | [Compose](it-tools) |
|                    | [SearXNG](https://docs.searxng.org/)         | Privacy-respecting meta search engine aggregating 70+ sources. | [GitHub](https://github.com/searxng/searxng) | [Compose](searxng) |
|                    | [UpSnap](https://github.com/seriousm4x/upsnap) | Wake-on-LAN dashboard to wake up network devices on demand. | [GitHub](https://github.com/seriousm4x/upsnap) | [Compose](upsnap) |
|                    | [Kiwix](https://www.kiwix.org/)              | Offline reader for Wikipedia, StackExchange, and other online wikis. | [GitHub](https://github.com/kiwix/kiwix-tools) | [Compose](kiwix) |
|                    | [Filebrowser](https://filebrowser.org/)     | Web-based file manager to browse, upload, download, and share files. | [GitHub](https://github.com/filebrowser/filebrowser) | [Compose](filebrowser) |
| **Finance**        | [Firefly III](https://www.firefly-iii.org) | "Firefly III" is a (self-hosted) manager for your personal finances. | [GitHub](https://github.com/firefly-iii/firefly-iii/) | [Compose](firefly-iii) |
|                    | [Actual Budget](https://actualbudget.org)                 | Actual Budget is a super fast and privacy-focused app for managing your finances. | [GitHub](https://github.com/actualbudget/actual) | [Compose](actual-budget) |
| **Server Monitoring**     | [cAdvisor](https://github.com/google/cadvisor) | Automatically monitors container metrics. | [GitHub](https://github.com/google/cadvisor) | [Compose](cadvisor) |
|                    | [Prometheus](https://prometheus.io/)         | Open-source monitoring system. | [GitHub](https://github.com/prometheus/prometheus) | [Compose](prometheus) |
|                    | [node-exporter](https://github.com/prometheus/node_exporter) | Exposes hardware- and kernel-related metrics. | [GitHub](https://github.com/prometheus/node_exporter) | [Compose](node-exporter) |
|                    | [Grafana](https://grafana.com/)              | Multi-platform open source analytics and interactive visualization web application. | [GitHub](https://github.com/grafana/grafana) | [Compose](grafana) |
|                    | [Scrutiny](https://github.com/AnalogJ/scrutiny) | WebUI for smartd S.M.A.R.T monitoring. | [GitHub](https://github.com/AnalogJ/scrutiny) | [Compose](scrutiny) |
|                    | [Uptime Kuma](https://uptime.kuma.pet/)      | Lightweight and fancy self-hosted monitoring tool. | [GitHub](https://github.com/louislam/uptime-kuma) | [Compose](uptime-kuma) |
|                    | [Speedtest Tracker](https://docs.speedtest-tracker.dev/) | Automated internet speed test scheduling with historical graphs. | [GitHub](https://github.com/alexjustesen/speedtest-tracker) | [Compose](speedtest-tracker) |
|                    | [Beszel](https://beszel.dev/)               | Lightweight self-hosted server monitoring hub and agent with historical graphs. | [GitHub](https://github.com/henrygd/beszel) | [Compose](beszel) |
| **AI / LLM**       | [Ollama + Open WebUI](https://ollama.com/)   | Local LLM inference with a ChatGPT-style web interface. | [GitHub](https://github.com/ollama/ollama) | [Compose](ollama) |
|                    | [Firecrawl](https://www.firecrawl.dev/)     | API service that crawls any URL and converts it to LLM-friendly Markdown. | [GitHub](https://github.com/firecrawl/firecrawl) | [Compose](firecrawl) |
| **Dev Tools**      | [Gitea](https://about.gitea.com/)            | Lightweight self-hosted Git service (GitHub/GitLab alternative). | [GitHub](https://github.com/go-gitea/gitea) | [Compose](gitea) |
|                    | [Windmill](https://www.windmill.dev/)       | Developer platform to build multi-step workflows, scripts, and internal tools. | [GitHub](https://github.com/windmill-labs/windmill) | [Compose](windmill) |
| **Recipes**        | [Tandoor Recipes](https://tandoor.dev/)      | Recipe manager and meal planner for your household. | [GitHub](https://github.com/TandoorRecipes/recipes) | [Compose](tandoor) |
|                    | [Mealie](https://mealie.io/)                 | Intuitive recipe manager with meal planning and recipe scraping. | [GitHub](https://github.com/mealie-recipes/mealie) | [Compose](mealie) |
| **Books**          | [Calibre-Web](https://github.com/janeczku/calibre-web) | Web-based ebook management and reader powered by Calibre. | [GitHub](https://github.com/janeczku/calibre-web) | [Compose](calibre-web) |
|                    | [Kavita](https://www.kavitareader.com/)     | Comic, manga, and book library server with a clean responsive UI. | [GitHub](https://github.com/Kareadita/Kavita) | [Compose](kavita) |
| **Notes**          | [Memos](https://usememos.com/)               | Lightweight, privacy-first note-taking and micro-journaling server with a clean UI. | [GitHub](https://github.com/usememos/memos) | [Compose](memos) |
|                    | [Linkding](https://github.com/sissbruecker/linkding) | Minimalist, fast, self-hosted bookmark manager written in Python. | [GitHub](https://github.com/sissbruecker/linkding) | [Compose](linkding) |
| **RSS**            | [FreshRSS](https://freshrss.org/)            | Self-hosted RSS feed aggregator, lightweight and customizable. | [GitHub](https://github.com/FreshRSS/FreshRSS) | [Compose](freshrss) |
| **Notifications**  | [ntfy](https://ntfy.sh/)                     | Simple push notification service with HTTP API (UnifiedPush). | [GitHub](https://github.com/binwiederhier/ntfy) | [Compose](ntfy) |
| **Automation**     | [n8n](https://n8n.io/)                       | Workflow automation tool (Zapier/Make alternative) with 400+ integrations. | [GitHub](https://github.com/n8n-io/n8n) | [Compose](n8n) |



# Auto-Update Compose Files

The included `update-compose.sh` script can automatically fetch the latest `docker-compose.yml` files from each service's upstream repository.

**Prerequisites:** `bash`, `curl`, `diff` (all standard on Linux).

### Quick Start

```bash
# Interactive mode — review and approve each change
./update-compose.sh -i

# Pull latest compose files for all services (shows summary only)
./update-compose.sh

# Show full diffs of what changed
./update-compose.sh --verbose

# Preview changes without modifying any files
./update-compose.sh --dry-run

# Update only a single service
./update-compose.sh --service immich --verbose

# Pull + restart changed containers
./update-compose.sh --apply
```

### Adding a New Service

Add an entry to `services.yaml`:

```yaml
  my-service:
    source_type: github_raw      # or github_release or url
    repo: owner/repo
    branch: main
    path: docker-compose.yml
```

# Port Conflict Checker

Many services default to the same host ports (e.g. `8080`). The included `check-ports.sh` script scans all compose files and reports conflicts.

```bash
# Check for port conflicts
./check-ports.sh

# Auto-resolve by reassigning duplicate host ports
./check-ports.sh --fix
```

# Catalog Validation

Catalog-changing pull requests use the same non-deploying validation command
locally and in GitHub Actions:

The command requires Python 3, Docker Compose, and PyYAML. Install it with
`python3 -m pip install pyyaml`.

```bash
python3 _scripts/validate_catalog.py
```

The canonical inventory is [catalog-validation.yaml](catalog-validation.yaml).
It enumerates all 64 maintained Compose examples, keeps archived examples
under `archive/` and generated output under `docs/` out of the active set, and
requires a manifest update when a new Compose file is added. The validator:

- runs `docker compose config --quiet` for every active entry;
- copies each file to a temporary directory and creates sanitized example
  `env_file` values, so local `.env` files and secrets are never read;
- reports every path, including the two documented template exceptions;
- runs non-mutating `bash -n` checks for each maintained shell script; and
- validates the `services.yaml` updater registry and README Compose links.

It never pulls images, builds images, starts containers, deploys services,
rewrites catalog files, or contacts private infrastructure. The two expected
template exceptions are intentionally enumerated in the manifest: Actual
Budget's comment-only environment block and Calibre-Web's
`<path_to_books>` placeholder are not valid until a user customizes the sample.
Immich, Linkding, Nextcloud, Prometheus, Tandoor, and Windmill are checked with
temporary sanitized environment defaults rather than any local environment
files.
The standalone `lidarr/` example is likewise documented as an intentionally
unlisted README row because the combined `media-server` stack is the advertised
catalog entry.

The separate scheduled updater can still be blocked at its pull-request step
by the repository's GitHub Actions permission setting (`GitHub Actions is not
permitted to create or approve pull requests`). The validation gate is
read-only and does not change that external setting.

# Planning

Committed implementation work is tracked in the
[Server Compose Linear project](https://linear.app/carteakey/project/server-compose-7a4e19322863).
The roadmap below is for ideas and possible future directions; do not duplicate
committed Linear issues in it or in GitHub Issues.

# Roadmap

- List will continue to grow, but will try to not be overwhelming.
- Individual README files for each compose.
- Website (Maybe).

# Contribution.

Feel free to open a pull request and add your favorite apps.
