function deletePlate(plateId) {
  fetch("/delete-plate", {
    method: "POST",
    body: JSON.stringify({ plateId: plateId }),
  }).then((_res) => {
    window.location.href = "/";
  });
}
