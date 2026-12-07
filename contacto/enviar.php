<?php
// Formulario de contacto de maarstudiocreativo.com
// Envía el mensaje al email del estudio usando el correo de Hostinger.
// No guarda nada en el servidor.

$destino = 'marfabregas@maarstudiocreativo.com';

// Páginas de respuesta según el idioma del formulario
$rutas = [
    'es' => ['/contacto/', '/contacto/gracias/', '/contacto/error/'],
    'ca' => ['/ca/contacte/', '/ca/contacte/gracies/', '/ca/contacte/error/'],
    'en' => ['/en/contact/', '/en/contact/thank-you/', '/en/contact/error/'],
];
$lang = (isset($_POST['lang']) && isset($rutas[$_POST['lang']])) ? $_POST['lang'] : 'es';
list($form, $gracias, $error) = $rutas[$lang];
$remitente = 'web@maarstudiocreativo.com'; // debe ser una dirección del propio dominio

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { header('Location: ' . $form); exit; }

// Trampa para bots: este campo está oculto y las personas lo dejan vacío
if (!empty($_POST['web'])) { header('Location: ' . $gracias); exit; }

function campo($k, $max = 200) {
    $v = isset($_POST[$k]) ? trim((string)$_POST[$k]) : '';
    $v = str_replace(["\r", "\n"], ' ', $v);
    return mb_substr($v, 0, $max);
}

$nombre   = campo('nombre');
$negocio  = campo('negocio');
$tipo     = campo('tipo', 40);
$email    = campo('email');
$telefono = campo('telefono', 40);
$mensaje  = isset($_POST['mensaje']) ? mb_substr(trim((string)$_POST['mensaje']), 0, 5000) : '';
$acepta   = !empty($_POST['privacidad']);

if ($nombre === '' || $mensaje === '' || !$acepta || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    header('Location: ' . $error); exit;
}

$asunto = '=?UTF-8?B?' . base64_encode("Nuevo contacto web: $nombre" . ($negocio ? " ($negocio)" : '')) . '?=';
$cuerpo = "Idioma: $lang\nNombre: $nombre\nNegocio: $negocio\nTipo: $tipo\nEmail: $email\nTeléfono: $telefono\n\nMensaje:\n$mensaje\n";
$cabeceras = "From: Web Maar Studio <$remitente>\r\nReply-To: $email\r\nContent-Type: text/plain; charset=UTF-8\r\n";

$ok = mail($destino, $asunto, $cuerpo, $cabeceras);
header('Location: ' . ($ok ? $gracias : $error));
exit;
