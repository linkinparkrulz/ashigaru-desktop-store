# syntax=docker/dockerfile:1
# The image this store publishes: Start9-Community's release build of the StartOS package
# (the "source" context, built by docker-bake.hcl from Start9-Community/ashigaru-desktop-startos
# at a release tag), with what StartOS sets at run time made part of the image. Umbrel and
# Archipelago set nothing but PASSWORD.
FROM source

# The settings startos/main.ts passes the container, as image defaults, so no platform can
# ship the desktop as a shell on the box by leaving one out. Keep them in step with main.ts.
ENV \
  PUID=1000 \
  PGID=1000 \
  TITLE=Ashigaru \
  CUSTOM_USER=ashigaru \
  NO_DECOR=true \
  DISABLE_OPEN_TOOLS=true \
  DISABLE_SUDO=true \
  DISABLE_TERMINALS=true \
  SELKIES_COMMAND_ENABLED=false \
  SELKIES_UI_SIDEBAR_SHOW_APPS=false \
  SELKIES_UI_SIDEBAR_SHOW_FILES=true \
  SELKIES_FILE_TRANSFERS=upload,download \
  SELKIES_VIDEO_FULLCOLOR=true \
  SELKIES_VIDEO_CRF=18,5-50

# The StartOS build says "Ashigaru for StartOS"; the path is checked so a change upstream fails the build
RUN test -f /etc/s6-overlay/s6-rc.d/init-adduser/branding && \
    echo "Ashigaru Desktop is loading ..." > /etc/s6-overlay/s6-rc.d/init-adduser/branding

# Without PASSWORD the desktop has no login at all, and it holds hot wallets. StartOS
# refuses to start it without one (main.ts); so does this image, then hands PID 1 to s6.
COPY --chmod=755 <<'SH' /usr/local/bin/require-password
#!/bin/sh
if [ -z "${PASSWORD}" ] && [ -z "${FILE__PASSWORD}" ]; then
  echo "Ashigaru Desktop: set PASSWORD (or FILE__PASSWORD); it does not run without a login." >&2
  exit 1
fi
exec /init "$@"
SH
ENTRYPOINT ["/usr/local/bin/require-password"]
