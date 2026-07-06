# HY Video Platform API Documentation

## Overview
The HY Video Platform provides a comprehensive RESTful API for video surveillance device management, offering unified control across multiple camera brands including Hikvision, Dahua, and Kedacom.

## Base URL
```
https://api.hyvideoplatform.com/v1
```

## Authentication
All API requests require authentication using API keys:
```http
Authorization: Bearer YOUR_API_KEY
```

## Rate Limits
- Free Tier: 1,000 requests per hour
- Basic Tier: 10,000 requests per hour  
- Premium Tier: Unlimited requests

## API Endpoints

### Device Management

#### List All Devices
```http
GET /devices
```

**Parameters:**
- `page` (optional): Page number (default: 1)
- `limit` (optional): Items per page (default: 50)
- `status` (optional): Filter by device status (online/offline)

**Response:**
```json
{
  "code": 200,
  "message": "success",
  "data": [
    {
      "device_id": "camera_001",
      "name": "Main Entrance Camera",
      "ip": "192.168.1.100",
      "status": "online",
      "manufacturer": "Hikvision",
      "model": "DS-2CD2T47G1-L",
      "last_heartbeat": "2024-01-15T14:30:00Z"
    }
  ],
  "pagination": {
    "page": 1,
    "limit": 50,
    "total": 150
  }
}
```

#### Get Device Details
```http
GET /devices/{device_id}
```

#### Add New Device
```http
POST /devices
Content-Type: application/json

{
  "name": "New Camera",
  "ip": "192.168.1.105",
  "username": "admin",
  "password": "password123",
  "manufacturer": "Dahua"
}
```

### Service Management

#### Get Service Status
```http
GET /services/status
```

**Response:**
```json
{
  "code": 200,
  "data": {
    "services": [
      {
        "name": "CMService",
        "status": "running",
        "uptime": "15d 4h 32m"
      },
      {
        "name": "DAService", 
        "status": "running",
        "uptime": "15d 4h 30m"
      }
    ]
  }
}
```

### System Information

#### Get System Info
```http
GET /system/info
```

**Response:**
```json
{
  "code": 200,
  "data": {
    "platform": "HY Video Platform",
    "version": "1.0.0",
    "build_time": "2024-01-15",
    "supported_protocols": ["ONVIF", "RTSP", "HTTP"],
    "max_devices": 10000
  }
}
```

## Error Handling

All errors follow standard HTTP status codes:

```json
{
  "code": 404,
  "error": "Device not found",
  "timestamp": "2024-01-15T14:30:00Z"
}
```

**Common Error Codes:**
- `400`: Bad Request - Invalid parameters
- `401`: Unauthorized - Invalid API key
- `403`: Forbidden - Insufficient permissions
- `404`: Not Found - Resource doesn't exist
- `429`: Too Many Requests - Rate limit exceeded
- `500`: Internal Server Error - System error

## SDKs and Libraries

We provide official SDKs for popular languages:

### Python
```python
from hy_video_api import HYVideoClient

client = HYVideoClient(api_key="your_api_key")
devices = client.list_devices()
```

### JavaScript
```javascript
import { HYVideoAPI } from '@hy-video/api';

const client = new HYVideoAPI({ apiKey: 'your_api_key' });
const devices = await client.devices.list();
```

### Java
```java
HYVideoClient client = new HYVideoClient("your_api_key");
List<Device> devices = client.getDevices();
```

## Integration Examples

### Smart Building Management
```python
# Monitor all cameras in a building
building_cameras = client.list_devices(filters={"location": "Building A"})
for camera in building_cameras:
    if camera.status == "offline":
        send_alert(f"Camera {camera.name} is offline")
```

### Retail Analytics
```javascript
// Track customer flow patterns
const entrance_cameras = await client.devices.list({tags: ["entrance"]});
const analytics = await client.analytics.getFootTraffic(entrance_cameras);
```

## Support and Resources

- **Documentation**: https://docs.hyvideoplatform.com
- **API Status**: https://status.hyvideoplatform.com
- **Support Portal**: https://support.hyvideoplatform.com
- **Community Forum**: https://community.hyvideoplatform.com

## Compliance and Security

Our platform complies with:
- **GDPR**: Data protection and privacy
- **SOC 2**: Security and availability standards
- **ISO 27001**: Information security management

All data transmission is encrypted using TLS 1.3, and we maintain 99.9% uptime SLA for enterprise customers.

---
*Ready to integrate? Get your API key at https://dashboard.hyvideoplatform.com*