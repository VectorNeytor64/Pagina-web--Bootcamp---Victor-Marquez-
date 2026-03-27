// Archivo de utilidades generales
console.log("Pizzeria Malaga: Sistema de valores cargado correctamente.");

// Función opcional para limpiar el pedido
function reiniciarPedido() {
    const inputs = document.querySelectorAll('.cantidad-pizza');
    inputs.forEach(input => input.value = 0);
    if (typeof calcularTotal === 'function') calcularTotal();
}
