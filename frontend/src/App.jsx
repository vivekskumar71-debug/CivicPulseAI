
import { useEffect, useState, useCallback, useRef } from 'react';
import { MapContainer, TileLayer, useMap, GeoJSON } from 'react-leaflet';
import 'leaflet/dist/leaflet.css';
import '@geoman-io/leaflet-geoman-free';
import '@geoman-io/leaflet-geoman-free/dist/leaflet-geoman.css';

const API_URL = 'http://127.0.0.1:8000/api/service-areas/my-area/';


function GeomanControls({ onAreaCreated }) {
  const map = useMap();

  useEffect(() => {
    map.pm.addControls({
      position: 'topright',
      drawPolygon: true,
      drawMarker: false,
      drawCircle: false,
      drawCircleMarker: false,
      drawPolyline: false,
      drawRectangle: false,
      editMode: true,
      dragMode: false,
      removalMode: true,
    });

    const handleCreate = (event) => {
      const coordinates = event.layer.toGeoJSON();
      map.removeLayer(event.layer);
      onAreaCreated(coordinates);
    };

    map.on('pm:create', handleCreate);

    return () => {
      map.off('pm:create', handleCreate);
      map.pm.removeControls();
    };
  }, [map, onAreaCreated]);

  return null;
}



function EditableGeoJSON({ data, onAreaEdited }) {
  const geoJsonRef = useRef(null);

  useEffect(() => {
    const geoJson = geoJsonRef.current;

    if (!geoJson) return;

    const handleEdit = (event) => {
      const editedLayer = event.layer || event.target;

      if (editedLayer && editedLayer.toGeoJSON) {
        onAreaEdited(editedLayer.toGeoJSON());
      }
    };

    geoJson.eachLayer((layer) => {
      layer.on('pm:edit', handleEdit);
      layer.on('pm:change', handleEdit);
      layer.on('pm:update', handleEdit);
    });

    return () => {
      geoJson.eachLayer((layer) => {
        layer.off('pm:edit', handleEdit);
        layer.off('pm:change', handleEdit);
        layer.off('pm:update', handleEdit);
      });
    };
  }, [data, onAreaEdited]);

  return <GeoJSON ref={geoJsonRef} data={data} />;
}


function App() {
  const [serviceArea, setServiceArea] = useState(null);
  const [saved, setSaved] = useState(false);
  const [loading, setLoading] = useState(true);
  const [message, setMessage] = useState('Loading service area...');

  const token = localStorage.getItem('access_token');

  useEffect(() => {
    const loadServiceArea = async () => {
      if (!token) {
        setMessage('Please log in as an officer first.');
        setLoading(false);
        return;
      }

      try {
        const response = await fetch(API_URL, {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        });

        if (response.status === 404) {
          setMessage('No service area saved yet. Draw a polygon.');
          return;
        }

        if (!response.ok) {
          throw new Error('Could not load service area.');
        }

        const data = await response.json();
        setServiceArea(data.polygon);
        setSaved(true);
        setMessage('Existing service area loaded.');
      } catch (error) {
        setMessage(error.message);
      } finally {
        setLoading(false);
      }
    };

    loadServiceArea();
  }, [token]);

  const handleAreaCreated = useCallback((coordinates) => {
    setServiceArea(coordinates);
    setSaved(false);
    setMessage('Polygon ready to save.');
  }, []);

  const handleAreaEdited = useCallback((coordinates) => {
    setServiceArea(coordinates);
    setSaved(false);
    setMessage('Edited polygon ready to save.');
  }, []);

  const handleSave = async () => {
    if (!serviceArea || !token) {
      setMessage('Draw a polygon and log in first.');
      return;
    }

    try {
      const response = await fetch(API_URL, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({
          polygon: serviceArea,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || 'Failed to save service area.');
      }

      setServiceArea(data.polygon);
      setSaved(true);
      setMessage('Service area saved successfully!');
    } catch (error) {
      setMessage(error.message);
    }
  };

  return (
    <div>
      <h2>Officer Service Area</h2>
      <p>Draw or edit a polygon to define your service area.</p>

      <MapContainer
        center={[8.8932, 76.6141]}
        zoom={13}
        style={{ height: '500px', width: '100%' }}
      >
        <TileLayer
          attribution='&copy; OpenStreetMap contributors'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />

        {serviceArea && (
          <EditableGeoJSON
          key={JSON.stringify(serviceArea)}
          data={serviceArea}
          onAreaEdited={handleAreaEdited}
          />
        )}

        <GeomanControls
          onAreaCreated={handleAreaCreated}
        />
      </MapContainer>

      <button
        onClick={handleSave}
        disabled={!serviceArea || saved || loading}
      >
        Save Service Area
      </button>

      <p>{loading ? 'Loading...' : message}</p>
    </div>
  );
}

export default App;
