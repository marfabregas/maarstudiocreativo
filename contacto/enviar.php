<?php
// Formulario de contacto de maarstudiocreativo.com
// Envía el mensaje al email del estudio usando el correo de Hostinger.
// No guarda nada en el servidor.

$destino = 'marfabregas@maarstudiocreativo.com';
$remitente = 'web@maarstudiocreativo.com'; // debe ser una dirección del propio dominio

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { header('Location: /contacto/'); exit; }

// Trampa para bots: este campo está oculto y las personas lo dejan vacío
if (!empty($_POST['web'])) { header('Location: /contacto/gracias/'); exit; }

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
    header('Location: /contacto/error/'); exit;
}

$asunto = '=?UTF-8?B?' . base64_encode("Nuevo contacto web: $nombre" . ($negocio ? " ($negocio)" : '')) . '?=';
$cuerpo = "Nombre: $nombre\nNegocio: $negocio\nTipo: $tipo\nEmail: $email\nTeléfono: $telefono\n\nMensaje:\n$mensaje\n";
$cabeceras = "From: Web Maar Studio <$remitente>\r\nReply-To: $email\r\nContent-Type: text/plain; charset=UTF-8\r\n";

$ok = mail($destino, $asunto, $cuerpo, $cabeceras);
header('Location: ' . ($ok ? '/contacto/gracias/' : '/contacto/error/'));
exit;
