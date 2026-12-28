// Clip buttons on the one-page takeaways: play one part of the video in YouTube's own player.
document.querySelectorAll(".clip-player").forEach(function (player) {
  var frame = player.querySelector("iframe");
  var buttons = player.querySelectorAll("button");
  buttons.forEach(function (button) {
    button.addEventListener("click", function () {
      buttons.forEach(function (other) { other.setAttribute("aria-pressed", String(other === button)); });
      frame.title = "Clip: " + button.dataset.title;
      frame.src = frame.src.split("?")[0] + "?start=" + button.dataset.start + "&end=" + button.dataset.end + "&autoplay=1";
      frame.scrollIntoView({ block: "nearest" });
    });
  });
});
