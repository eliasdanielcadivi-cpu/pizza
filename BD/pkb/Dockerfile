FROM alpine:latest

# Install dependencies
RUN apk add --no-cache ca-certificates dumb-init curl nodejs npm

# Copy the PocketBase binary from the host
COPY ./pocketbase /pocketbase/pocketbase
RUN chmod +x /pocketbase/pocketbase

# Create scripts directory and copy initialization script
RUN mkdir -p /scripts
COPY ./scripts/init-pocketbase.sh /scripts/init-pocketbase.sh
COPY ./scripts/create_admin.js /scripts/create_admin.js

# Make the script executable
RUN chmod +x /scripts/init-pocketbase.sh

# Create a volume for the data
VOLUME /pb_data

# Expose the port
EXPOSE 8090

# Use dumb-init to handle signals properly
ENTRYPOINT ["/usr/bin/dumb-init", "--"]

# Default command
CMD ["/scripts/init-pocketbase.sh"]