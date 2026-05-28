import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
    stages: [
        { duration: '10s', target: 50 },
        { duration: '20s', target: 100 },
        { duration: '10s', target: 0 }
    ],
    thresholds: {
        http_req_failed: ['rate<0.01'],
        http_req_duration: ['p(95)<50'],
    },
};

export default function () {
    const res = http.get('http://localhost:8000/ping');

    check(res, {
        'status är 200 OK': (r) => r.status === 200,
        'svarar pong': (r) => {
            try {
                const data = r.json();
                return data.message === 'pong';
            } catch (e) {
                return false;
            }
        }
    });

    sleep(1);
}