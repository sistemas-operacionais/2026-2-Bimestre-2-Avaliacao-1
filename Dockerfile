FROM golang:1.25-alpine AS build

WORKDIR /src
COPY go.mod ./
COPY src/go ./src/go
RUN CGO_ENABLED=0 GOOS=linux go build -trimpath -ldflags="-s -w" -o /out/regex-chamados ./src/go

FROM scratch
COPY --from=build /out/regex-chamados /regex-chamados
USER 65532:65532
ENTRYPOINT ["/regex-chamados"]
