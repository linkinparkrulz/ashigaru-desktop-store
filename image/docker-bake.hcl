# Builds the published image in one BuildKit run: "source" is Start9-Community's StartOS
# package at a release tag (checked out by publish-image.yml), and "image" is Dockerfile
# here on top of it. Only "image" is pushed.
#
#   SOURCE=path/to/checkout IMAGE=ghcr.io/owner/ashigaru-desktop TAG=1.5.1-0 \
#     docker buildx bake -f image/docker-bake.hcl image

variable "SOURCE" { default = "source" }
variable "IMAGE" { default = "ghcr.io/linkinparkrulz/ashigaru-desktop" }
variable "TAG" { default = "dev" }
variable "VERSION" { default = "" }
variable "REVISION" { default = "" }
variable "REPOSITORY_URL" { default = "https://github.com/linkinparkrulz/ashigaru-desktop-store" }
# linux/amd64, and linux/arm64 too once the package release builds for aarch64 (publish-image.yml decides)
variable "PLATFORMS" { default = "linux/amd64" }

target "source" {
  context    = SOURCE
  dockerfile = "Dockerfile"
  platforms  = split(",", PLATFORMS)
}

target "image" {
  context    = "image"
  dockerfile = "Dockerfile"
  contexts   = { source = "target:source" }
  platforms  = split(",", PLATFORMS)
  tags       = ["${IMAGE}:${TAG}"]
  labels = {
    "org.opencontainers.image.title"       = "Ashigaru Desktop"
    "org.opencontainers.image.description" = "Ashigaru Desktop in a browser-streamed Linux desktop (LinuxServer Selkies)"
    "org.opencontainers.image.source"      = REPOSITORY_URL
    "org.opencontainers.image.version"     = VERSION
    "org.opencontainers.image.revision"    = REVISION
    "org.opencontainers.image.licenses"    = "GPL-3.0"
  }
}
