import http from 'k6/http';
import { check, sleep } from 'k6';

export let options = {
    vus: 50,
    duration: '30s',
}

export default function () {
    const IP = "13.61.151.169";

    // flask sync
    //const url = `http://${IP}/submit_sync`;

    // flask async
    //const url = `http://${IP}/submit_async`;

    //fast api
    const url = `http://${IP}/submit`;

    let randomSubstring = Math.random().toString(36).substring(7);
    
    let payload = {
        first_name: `Imie_${randomSubstring}`,
        last_name: `Nazwisko_${randomSubstring}`
    };

    // let params = {
    //     headers: {
    //         'Content-Type': 'application/json',
    //     }
    // }

    let response = http.post(url, payload);

    if (response.status !== 200) {
        console.log(`BŁĄD! Status: ${response.status} | Odpowiedź serwera: ${response.body}`);
    }

    check(response, {
        'is status 200': (r) => r.status === 200,
    });

    sleep(0.5);

}