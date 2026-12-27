// Both video exporters must reject stale timings before drawing any frames.
const {rotation, legacy, styles} = require('./presenters.json');
module.exports = function checkPresenter(id, timing, preview = false) {
  const video = require('./content.json').find(v => v.id === id);
  if (!video) throw Error('Missing LearnX script: ' + id);
  const n = parseInt(id, 10);
  const fallback = n >= 22 ? rotation[(n - 22) % rotation.length]
                 : n >= 16 ? legacy[(n - 16) % legacy.length] : 'classic';
  const style = video.style === undefined ? fallback : video.style;
  if (!Object.hasOwn(styles, style)) throw Error('Unknown LearnX style: ' + style);
  // Historical classic exports predate both timing fields.
  if (n < 16 && style === 'classic' && !timing.style && !timing.voice) return;
  const voice = styles[style].voice;
  if (timing.style !== style || (!preview && timing.voice !== voice)) {
    throw Error(id + ' needs ' + style + ' / ' + voice + '. Rebuild audio and timings with audio.py');
  }
};
