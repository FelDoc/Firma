<?php
/* Ruftakt – freie Termine als JSON.
   Antwort: {ok, days:[{date, slots:[{time, key, status:"free"|"booked"|"past"}]}], topics} */
require __DIR__ . '/lib.php';

if (($_SERVER['REQUEST_METHOD'] ?? 'GET') !== 'GET') nalvo_json(['ok' => false, 'message' => 'Nur GET erlaubt.'], 405);

try {
    $store = nalvo_read_store();
    nalvo_json(['ok' => true, 'days' => nalvo_days($store), 'topics' => array_values($CFG['topics'])]);
} catch (Throwable $e) {
    nalvo_json(['ok' => false, 'message' => 'Die Termine konnten nicht geladen werden.'], 500);
}
