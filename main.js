$(function () {
  $("html").addClass("js");
  $(".menu").on("click", function () {
    var open = $("nav").toggleClass("open").hasClass("open");
    $(this).attr("aria-expanded", open);
  });
  // project boxes slide in from the right once, when scrolled into view
  var boxes = $(".project");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { $(e.target).addClass("in"); io.unobserve(e.target); } });
    }, { threshold: 0.25 });
    boxes.each(function () { io.observe(this); });
  } else { boxes.addClass("in"); }
  // keyboard users get the same colour change as mouse hover
  boxes.attr("tabindex", 0);
});
